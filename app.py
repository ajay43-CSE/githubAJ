from collections import deque
from datetime import date, datetime, timedelta, timezone
from functools import wraps
from pathlib import Path
import hmac
import json
import os
import re
import secrets
from threading import Lock, RLock
from time import monotonic
from werkzeug.exceptions import HTTPException
from werkzeug.security import check_password_hash
from werkzeug.utils import secure_filename
from urllib.parse import urlparse
from flask import Flask, jsonify, render_template, request, redirect, send_from_directory, session, url_for

app = Flask(__name__, template_folder="views", static_folder="public")
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "hospital_data.json"
CATALOG_SEED_FILE = DATA_DIR / "catalog_seed.json"
ADMIN_CONFIG_FILE = DATA_DIR / "admin_config.json"
PUBLIC_SITE_DIR = BASE_DIR.parent
DATA_LOCK = RLock()
CONTACT_RATE_LIMIT = 5
CONTACT_RATE_WINDOW_SECONDS = 15 * 60
CONTACT_RATE_LOCK = Lock()
CONTACT_RATE_ATTEMPTS = {}


def read_admin_config():
    if not ADMIN_CONFIG_FILE.exists():
        return {}
    with ADMIN_CONFIG_FILE.open("r", encoding="utf-8") as config_file:
        config = json.load(config_file)
    if not isinstance(config, dict):
        raise ValueError("Admin config must contain a JSON object.")
    return config


app.secret_key = os.environ.get("GK_SECRET_KEY") or read_admin_config().get("secret_key") or secrets.token_hex(32)
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("GK_COOKIE_SECURE", "").lower() == "true",
    PERMANENT_SESSION_LIFETIME=timedelta(hours=8),
    MAX_CONTENT_LENGTH=5 * 1024 * 1024,
)

PUBLIC_API_ROUTES = {
    ("GET", "/api/departments"),
    ("GET", "/api/doctors"),
    ("GET", "/api/catalog"),
    ("GET", "/api/hospital"),
    ("POST", "/api/appointments"),
    ("POST", "/api/contacts"),
}


@app.before_request
def require_admin_authentication():
    if request.path.startswith("/admin") and request.endpoint != "admin_login":
        if not session.get("admin_authenticated"):
            return redirect(url_for("admin_login", next=request.path))
    if request.path.startswith("/api") and (request.method, request.path) not in PUBLIC_API_ROUTES:
        if not session.get("admin_authenticated"):
            return jsonify({
                "success": False,
                "message": "Please sign in before accessing this information."
            }), 401


@app.errorhandler(413)
def request_too_large(_error):
    if request.path.startswith("/api"):
        return jsonify({"success": False, "message": "The request is too large."}), 413
    return "Request too large. Uploads are limited to 5 MB.", 413


@app.errorhandler(HTTPException)
def handle_http_exception(error):
    if not request.path.startswith("/api/"):
        return error
    messages = {
        400: "The request is invalid. Please check your information.",
        401: "Please sign in before accessing this information.",
        404: "The requested API endpoint was not found.",
        405: "This request method is not supported.",
        413: "The request is too large.",
        415: "Send the request as JSON.",
        422: "Please correct the information and try again.",
        429: "Too many requests. Please wait and try again.",
    }
    status = error.code or 500
    return jsonify({
        "success": False,
        "message": messages.get(status, "The request could not be completed.")
    }), status


@app.errorhandler(Exception)
def handle_unexpected_exception(error):
    if isinstance(error, HTTPException):
        return handle_http_exception(error)
    app.logger.exception("Unhandled server error for %s", request.path)
    if request.path.startswith("/api/"):
        return jsonify({
            "success": False,
            "message": "Unable to process your request. Please try again later."
        }), 500
    return "Internal Server Error", 500


@app.after_request
def ensure_enquiry_response_body(response):
    if (
        request.path == "/api/contacts"
        and request.method == "POST"
        and not response.get_data()
    ):
        app.logger.error("Empty response body from %s; returning a JSON error.", request.path)
        return app.make_response(api_error("Unable to submit your enquiry. Please try again.", 500))
    return response


def text_field(payload, field):
    if not hasattr(payload, "get"):
        return ""
    value = payload.get(field)
    return value.strip() if isinstance(value, str) else ""


def json_payload():
    payload = request.get_json(silent=True)
    return payload if isinstance(payload, dict) else {}


def api_error(message, status):
    return jsonify({"success": False, "message": message}), status


def enquiry_success_response(enquiry_id, status):
    message = "Your enquiry has been submitted successfully."
    return jsonify({
        "success": True,
        "message": message,
        "enquiryId": enquiry_id,
        "data": {"enquiryId": enquiry_id},
    }), status


def clean_enquiry_field(value):
    if not isinstance(value, str):
        return ""
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", value).strip()


def contact_rate_limited(client_ip):
    now = monotonic()
    with CONTACT_RATE_LOCK:
        attempts = CONTACT_RATE_ATTEMPTS.setdefault(client_ip, deque())
        while attempts and now - attempts[0] >= CONTACT_RATE_WINDOW_SECONDS:
            attempts.popleft()
        if len(attempts) >= CONTACT_RATE_LIMIT:
            return True
        attempts.append(now)
        return False


def enquiry_fields_match(contact, submitted_fields):
    return all(contact.get(field) == value for field, value in submitted_fields.items())


def recent_duplicate_enquiry(contacts, submitted_fields, now):
    cutoff = now - timedelta(seconds=CONTACT_RATE_WINDOW_SECONDS)
    for contact in contacts:
        if not enquiry_fields_match(contact, submitted_fields):
            continue
        created_at = contact.get("createdAt")
        if not isinstance(created_at, str):
            continue
        try:
            submitted_at = datetime.fromisoformat(created_at)
        except ValueError:
            continue
        if submitted_at.tzinfo is None:
            submitted_at = submitted_at.replace(tzinfo=timezone.utc)
        if cutoff <= submitted_at <= now:
            return contact
    return None


def admin_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("admin_authenticated"):
            return jsonify({"error": "Administrator authentication is required."}), 401
        return view(*args, **kwargs)
    return wrapped


def save_doctor_photo(uploaded_image, doctor_id):
    extension = Path(uploaded_image.filename).suffix.lower()
    if extension not in {".jpg", ".jpeg", ".png", ".webp"}:
        return None, "Doctor photos must be JPG, PNG, or WebP images."
    signature = uploaded_image.stream.read(12)
    uploaded_image.stream.seek(0)
    valid_signature = (
        (extension in {".jpg", ".jpeg"} and signature.startswith(b"\xff\xd8\xff"))
        or (extension == ".png" and signature.startswith(b"\x89PNG\r\n\x1a\n"))
        or (extension == ".webp" and signature.startswith(b"RIFF") and signature[8:12] == b"WEBP")
    )
    if not valid_signature:
        return None, "The uploaded file does not match a supported image format."
    filename = f"doctor-{doctor_id}-{secrets.token_hex(8)}{extension}"
    upload_dir = BASE_DIR / "public" / "uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)
    uploaded_image.save(upload_dir / secure_filename(filename))
    return url_for("static", filename=f"uploads/{filename}"), None


def duplicate_doctor_image(data, image, excluding_id=None):
    if not image:
        return False
    return any(
        doctor.get("id") != excluding_id and doctor.get("image") == image
        for doctor in data.get("doctors", [])
    )


def ensure_data_file():
    DATA_DIR.mkdir(exist_ok=True)
    if not DATA_FILE.exists():
        default_data = {
            "departments": [
                {"id": "cardiology", "name": "Cardiology", "description": "Heart health and diagnostics"},
                {"id": "neurology", "name": "Neurology", "description": "Brain and nerve care"},
                {"id": "orthopedics", "name": "Orthopedics", "description": "Bone and joint treatment"},
                {"id": "pediatrics", "name": "Pediatrics", "description": "Child and newborn care"},
                {"id": "dermatology", "name": "Dermatology", "description": "Skin and hair care"},
                {"id": "gynecology", "name": "Gynecology", "description": "Women’s health"},
                {"id": "gastroenterology", "name": "Gastroenterology", "description": "Digestive health"},
                {"id": "urology", "name": "Urology", "description": "Urinary health"},
                {"id": "endocrinology", "name": "Endocrinology", "description": "Hormonal health"},
                {"id": "pulmonology", "name": "Pulmonology", "description": "Lung and breathing care"},
                {"id": "ophthalmology", "name": "Ophthalmology", "description": "Eye care"},
                {"id": "ent", "name": "ENT", "description": "Ear, nose, and throat care"},
            ],
            "doctors": [
                {
                    "id": 1,
                    "name": "Dr. Nisha Rao",
                    "departmentId": "cardiology",
                    "specialty": "Interventional Cardiology",
                    "experience": "14 years",
                    "education": "MD, DM Cardiology",
                    "availability": "Mon, Wed, Fri",
                    "bio": "Heart care specialist",
                    "image": "https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=900&q=80",
                    "consultation": "Heart rhythm disorders and coronary evaluation",
                    "location": "Cardiology Tower, Floor 3"
                },
                {
                    "id": 2,
                    "name": "Dr. Arjun Malhotra",
                    "departmentId": "cardiology",
                    "specialty": "Cardiac Electrophysiology",
                    "experience": "11 years",
                    "education": "MBBS, DM Cardiology",
                    "availability": "Tue, Thu, Sat",
                    "bio": "Heart rhythm specialist",
                    "image": "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?auto=format&fit=crop&w=900&q=80",
                    "consultation": "Arrhythmia care and rhythm monitoring",
                    "location": "Cardiology Tower, Floor 3"
                }
            ],
            "appointments": [
                {
                    "id": 1,
                    "patientName": "Sample Patient",
                    "patientPhone": "+91 98765 43210",
                    "patientEmail": "sample@example.com",
                    "department": "cardiology",
                    "doctorId": 1,
                    "date": "2026-11-02",
                    "time": "10:30 AM",
                    "message": "Demo appointment",
                    "status": "pending"
                }
            ],
            "contacts": []
        }
        if CATALOG_SEED_FILE.exists():
            with CATALOG_SEED_FILE.open("r", encoding="utf-8") as seed_file:
                catalog_seed = json.load(seed_file)
            if normalize_doctor_images(catalog_seed):
                CATALOG_SEED_FILE.write_text(
                    json.dumps(catalog_seed, indent=2),
                    encoding="utf-8"
                )
            default_data["departments"] = catalog_seed["departments"]
            default_data["doctors"] = catalog_seed["doctors"]
        default_data["hospital"] = {
            "name": "GK Hospital",
            "tagline": "Care Beyond Boundaries",
            "address": "45 Green Park Road, Bengaluru, Karnataka 560001",
            "phone": "+91 7449014779",
            "email": "care@gkhospital.example",
            "hours": "Mon-Sat: 8:00 AM - 8:00 PM; Emergency: 24/7",
        }
        DATA_FILE.write_text(json.dumps(default_data, indent=2), encoding="utf-8")


def normalize_doctor_images(data):
    changed = False
    for doctor in data.get("doctors", []):
        doctor_id = doctor.get("id")
        current_image = doctor.get("image")
        if isinstance(doctor_id, int) and 1 <= doctor_id <= 31:
            mapped_image = f"/doctor-portraits/doctor-{doctor_id}.jpg"
            if not current_image or current_image.startswith("https://randomuser.me/"):
                doctor["image"] = mapped_image
                changed = True
    return changed


def read_data():
    with DATA_LOCK:
        ensure_data_file()
        if CATALOG_SEED_FILE.exists():
            with CATALOG_SEED_FILE.open("r", encoding="utf-8") as seed_file:
                catalog_seed = json.load(seed_file)
            if normalize_doctor_images(catalog_seed):
                CATALOG_SEED_FILE.write_text(
                    json.dumps(catalog_seed, indent=2),
                    encoding="utf-8"
                )
        with DATA_FILE.open("r", encoding="utf-8") as fh:
            data = json.load(fh)
        if normalize_doctor_images(data):
            write_data(data)
        return data


def write_data(data):
    with DATA_LOCK:
        temporary_file = DATA_FILE.with_name(f"{DATA_FILE.name}.{secrets.token_hex(8)}.tmp")
        try:
            with temporary_file.open("w", encoding="utf-8") as fh:
                json.dump(data, fh, indent=2)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(temporary_file, DATA_FILE)
        finally:
            try:
                temporary_file.unlink()
            except FileNotFoundError:
                pass


@app.route("/")
def root_redirect():
    return send_from_directory(PUBLIC_SITE_DIR, "index.html")


@app.route("/doctor-portraits/<filename>")
def doctor_portrait(filename):
    if not re.fullmatch(r"doctor-(?:[1-9]|[12][0-9]|3[01])\.jpg", filename):
        return "Not found.", 404
    return send_from_directory(PUBLIC_SITE_DIR / "doctor-portraits", filename)


@app.route("/<path:filename>")
def public_file(filename):
    allowed_files = {
        "index.html",
        "departments.html",
        "doctors.html",
        "about.html",
        "facilities.html",
        "appointment.html",
        "contact.html",
        "style.css",
        "script.js",
        "image-fallback.svg",
    }
    if filename not in allowed_files:
        if filename.startswith("api/"):
            return api_error("The requested API endpoint was not found.", 404)
        return jsonify({"error": "Not found."}), 404
    return send_from_directory(PUBLIC_SITE_DIR, filename)


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    error = ""
    if request.method == "POST":
        admin_config = read_admin_config()
        username = os.environ.get("GK_ADMIN_USERNAME") or admin_config.get("username", "")
        password_hash = os.environ.get("GK_ADMIN_PASSWORD_HASH") or admin_config.get("password_hash", "")
        if not username or not password_hash:
            error = "Admin access is not configured. Set GK_ADMIN_USERNAME and GK_ADMIN_PASSWORD_HASH."
        elif (
            hmac.compare_digest(request.form.get("username", "").encode("utf-8"), username.encode("utf-8"))
            and check_password_hash(password_hash, request.form.get("password", ""))
        ):
            session.clear()
            session["admin_authenticated"] = True
            session.permanent = True
            target = request.args.get("next", "")
            if not target.startswith("/admin"):
                target = "/admin"
            return redirect(target)
        else:
            error = "The username or password is incorrect."
    return render_template("login.html", error=error)


@app.route("/admin/logout", methods=["POST"])
def admin_logout():
    session.clear()
    return redirect(url_for("admin_login"))


@app.route("/admin")
def dashboard():
    data = read_data()
    return render_template("dashboard.html", data=data)


@app.route("/admin/departments")
def departments_page():
    data = read_data()
    return render_template("departments.html", data=data)


@app.route("/admin/doctors")
def doctors_page():
    data = read_data()
    return render_template("doctors.html", data=data)


@app.route("/admin/appointments")
def appointments_page():
    data = read_data()
    return render_template("appointments.html", data=data)


@app.route("/admin/enquiries")
def enquiries_page():
    data = read_data()
    return render_template("enquiries.html", data=data)


@app.route("/api/departments", methods=["GET"])
def get_departments():
    data = read_data()
    return jsonify({"departments": data.get("departments", [])})


@app.route("/api/departments", methods=["POST"])
def add_department():
    payload = json_payload()
    name = text_field(payload, "name")
    description = text_field(payload, "description")
    if not name:
        return jsonify({"error": "Department name is required."}), 400

    data = read_data()
    department_id = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:40]
    if not department_id:
        return jsonify({"error": "Department name must contain letters or numbers."}), 400
    dep_exists = any(item["id"] == department_id for item in data["departments"])
    if dep_exists:
        return jsonify({"error": "Department already exists."}), 400

    data["departments"].append({
        "id": department_id,
        "name": name,
        "description": description or "General department care"
    })
    write_data(data)
    return jsonify({"message": "Department added successfully.", "department": data["departments"][-1]}), 201


@app.route("/api/doctors", methods=["GET"])
def get_doctors():
    data = read_data()
    return jsonify({"doctors": data.get("doctors", [])})


@app.route("/api/doctors/<int:doctor_id>", methods=["GET"])
@admin_required
def get_doctor(doctor_id):
    data = read_data()
    doctor = next((item for item in data.get("doctors", []) if item.get("id") == doctor_id), None)
    if not doctor:
        return api_error("Doctor not found.", 404)
    return jsonify({"doctor": doctor})


@app.route("/api/catalog", methods=["GET"])
def get_catalog():
    data = read_data()
    return jsonify({
        "departments": data.get("departments", []),
        "doctors": data.get("doctors", []),
    })


@app.route("/api/hospital", methods=["GET"])
def get_hospital_info():
    data = read_data()
    return jsonify({"hospital": data.get("hospital", {})})


@app.route("/api/hospital", methods=["PUT"])
@admin_required
def update_hospital_info():
    payload = json_payload()
    required = ["name", "tagline", "address", "phone", "email", "hours"]
    hospital = {field: text_field(payload, field) for field in required}
    if any(not hospital[field] for field in required):
        return jsonify({"error": "All hospital information fields are required."}), 400
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", hospital["email"]):
        return jsonify({"error": "Enter a valid hospital email address."}), 400
    if not re.fullmatch(r"[0-9+\-()\s]{7,20}", hospital["phone"]):
        return jsonify({"error": "Enter a valid hospital phone number."}), 400
    data = read_data()
    data["hospital"] = hospital
    write_data(data)
    return jsonify({"message": "Hospital information updated.", "hospital": hospital})


@app.route("/api/doctors", methods=["POST"])
def add_doctor():
    payload = request.form if request.mimetype == "multipart/form-data" else json_payload()
    required = ["name", "departmentId", "specialty", "experience", "education", "availability", "bio", "consultation", "location"]
    for field in required:
        if not text_field(payload, field):
            return jsonify({"error": f"{field} is required."}), 400

    data = read_data()
    values = {field: text_field(payload, field) for field in required}
    if not any(item["id"] == values["departmentId"] for item in data["departments"]):
        return jsonify({"error": "Select a valid department."}), 400
    new_id = max([doctor.get("id", 0) for doctor in data["doctors"]], default=0) + 1
    image = text_field(payload, "image")
    if image:
        parsed_image = urlparse(image)
        if parsed_image.scheme != "https" or not parsed_image.netloc:
            return jsonify({"error": "Photo URL must use HTTPS."}), 400
        if duplicate_doctor_image(data, image):
            return jsonify({"error": "This profile photo is already assigned to another doctor."}), 409
    uploaded_image = request.files.get("imageFile")
    if uploaded_image and uploaded_image.filename:
        image, error = save_doctor_photo(uploaded_image, new_id)
        if error:
            return jsonify({"error": error}), 400
        if duplicate_doctor_image(data, image):
            return jsonify({"error": "This profile photo is already assigned to another doctor."}), 409
    if not image:
        return jsonify({"error": "A unique doctor profile photo is required."}), 400
    doctor = {
        "id": new_id,
        "name": values["name"],
        "departmentId": values["departmentId"],
        "specialty": values["specialty"],
        "experience": values["experience"],
        "education": values["education"],
        "availability": values["availability"],
        "consultationHours": text_field(payload, "consultationHours") or "Mon-Sat, 9:00 AM-5:00 PM",
        "bio": values["bio"],
        "image": image,
        "consultation": values["consultation"],
        "location": values["location"],
    }
    data["doctors"].append(doctor)
    write_data(data)
    return jsonify({"message": "Doctor added successfully.", "doctor": doctor}), 201


@app.route("/api/doctors/<int:doctor_id>", methods=["PUT"])
@admin_required
def update_doctor(doctor_id):
    payload = request.form if request.mimetype == "multipart/form-data" else json_payload()
    data = read_data()
    doctor = next((item for item in data["doctors"] if item.get("id") == doctor_id), None)
    if not doctor:
        return api_error("Doctor not found.", 404)

    required_text_fields = {
        "name", "departmentId", "specialty", "experience", "education",
        "availability", "bio", "consultation",
    }
    optional_text_fields = {
        "consultationHours", "contactPhone", "email", "languages", "branch", "location",
    }
    editable_fields = required_text_fields | optional_text_fields | {
        "consultationFee", "appointmentAvailability", "isActive", "image",
    }
    uploaded_image = request.files.get("imageFile")
    has_upload = bool(uploaded_image and uploaded_image.filename)
    if not any(field in payload for field in editable_fields) and not has_upload:
        return api_error("Provide at least one doctor field to update.", 400)

    updates = {}
    for field in required_text_fields | optional_text_fields:
        if field not in payload:
            continue
        value = payload.get(field)
        if not isinstance(value, str):
            return api_error(f"{field} must be text.", 400)
        value = value.strip()
        if field in required_text_fields and not value:
            return api_error(f"{field} is required.", 400)
        updates[field] = value

    if "departmentId" in updates and not any(
        item.get("id") == updates["departmentId"] for item in data.get("departments", [])
    ):
        return api_error("Select a valid department.", 400)

    if "consultationFee" in payload:
        fee = payload.get("consultationFee")
        if isinstance(fee, bool) or not isinstance(fee, (str, int, float)):
            return api_error("Consultation fee must be a non-negative amount.", 400)
        fee = str(fee).strip()
        if fee and not re.fullmatch(r"\d+(?:\.\d{1,2})?", fee):
            return api_error("Consultation fee must be a non-negative amount with up to two decimal places.", 400)
        updates["consultationFee"] = fee

    if "contactPhone" in updates and updates["contactPhone"] and not re.fullmatch(
        r"[0-9+\-()\s]{7,24}", updates["contactPhone"]
    ):
        return api_error("Enter a valid doctor contact number.", 400)
    if "email" in updates and updates["email"] and not re.fullmatch(
        r"[^\s@]+@[^\s@]+\.[^\s@]+", updates["email"]
    ):
        return api_error("Enter a valid doctor email address.", 400)

    for field in ("appointmentAvailability", "isActive"):
        if field not in payload:
            continue
        value = payload.get(field)
        if isinstance(value, str):
            normalized_value = value.strip().lower()
            if normalized_value not in {"true", "false"}:
                return api_error(f"{field} must be true or false.", 400)
            value = normalized_value == "true"
        if not isinstance(value, bool):
            return api_error(f"{field} must be true or false.", 400)
        updates[field] = value

    uploaded_image_url = None
    image_value = payload.get("image", "")
    if "image" in payload and not isinstance(image_value, str):
        return api_error("Profile image URL must be text.", 400)
    image_url = image_value.strip()
    if has_upload:
        uploaded_image_url, error = save_doctor_photo(uploaded_image, doctor_id)
        if error:
            return api_error(error, 400)
    elif image_url:
        parsed_image = urlparse(image_url)
        local_image = (
            re.fullmatch(r"/doctor-portraits/doctor-(?:[1-9]|[12][0-9]|3[01])\.jpg", image_url)
            or re.fullmatch(
                r"/(?:public|static)/uploads/doctor-\d+-[a-f0-9]{16}\.(?:jpg|jpeg|png|webp)",
                image_url
            )
        )
        if not local_image and (parsed_image.scheme != "https" or not parsed_image.netloc):
            return api_error("Photo URL must use HTTPS or a supported local doctor image.", 400)
        if duplicate_doctor_image(data, image_url, excluding_id=doctor_id):
            return api_error("This profile photo is already assigned to another doctor.", 409)
        updates["image"] = image_url

    previous_image = doctor.get("image")
    if uploaded_image_url:
        updates["image"] = uploaded_image_url
    doctor.update(updates)
    try:
        write_data(data)
    except OSError:
        if uploaded_image_url:
            saved_filename = Path(urlparse(uploaded_image_url).path).name
            saved_path = BASE_DIR / "public" / "uploads" / saved_filename
            try:
                saved_path.unlink()
            except OSError as cleanup_error:
                app.logger.warning("Could not remove an uncommitted doctor image: %s", cleanup_error)
        raise

    if doctor.get("image") != previous_image and isinstance(previous_image, str):
        old_filename = re.fullmatch(
            r"/(?:public|static)/uploads/(doctor-\d+-[a-f0-9]{16}\.(?:jpg|jpeg|png|webp))",
            previous_image,
        )
        if old_filename:
            old_path = BASE_DIR / "public" / "uploads" / old_filename.group(1)
            try:
                old_path.unlink()
            except OSError as cleanup_error:
                app.logger.warning("Could not remove replaced doctor image %s: %s", previous_image, cleanup_error)

    return jsonify({"message": "Doctor updated successfully.", "doctor": doctor})


@app.route("/api/appointments", methods=["GET"])
def get_appointments():
    data = read_data()
    return jsonify({"appointments": data.get("appointments", [])})


@app.route("/api/appointments", methods=["POST"])
def add_appointment():
    payload = json_payload()
    required = ["patientName", "patientPhone", "patientEmail", "department", "doctorId", "date", "time", "message"]
    for field in required:
        value = payload.get(field)
        if field == "doctorId":
            if value is None or not str(value).strip():
                return jsonify({"error": f"{field} is required."}), 400
        elif not text_field(payload, field):
            return jsonify({"error": f"{field} is required."}), 400

    try:
        appointment_date = date.fromisoformat(payload["date"])
        doctor_id = int(payload["doctorId"])
    except (TypeError, ValueError):
        return jsonify({"error": "Choose a valid doctor and appointment date."}), 400
    if appointment_date < date.today():
        return jsonify({"error": "Appointments cannot be requested for a past date."}), 400
    valid_times = {"09:00 AM", "10:30 AM", "12:00 PM", "02:00 PM", "03:30 PM", "05:00 PM"}
    if payload["time"] not in valid_times:
        return jsonify({"error": "Choose one of the available consultation time slots."}), 400
    patient_email = text_field(payload, "patientEmail")
    patient_phone = text_field(payload, "patientPhone")
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", patient_email):
        return jsonify({"error": "Enter a valid email address."}), 400
    if not re.fullmatch(r"[0-9+\-()\s]{7,20}", patient_phone):
        return jsonify({"error": "Enter a valid mobile number."}), 400

    data = read_data()
    department_id = payload["department"].strip()
    if not any(item["id"] == department_id for item in data["departments"]):
        return jsonify({"error": "Choose a valid department."}), 400
    selected_doctor = next((item for item in data["doctors"] if item["id"] == doctor_id and item["departmentId"] == department_id), None)
    if not selected_doctor:
        return jsonify({"error": "Choose a doctor from the selected department."}), 400
    if selected_doctor.get("isActive") is False:
        return jsonify({"error": "This doctor is not currently accepting appointments."}), 400
    if selected_doctor.get("appointmentAvailability") is False:
        return jsonify({"error": "This doctor is currently unavailable for appointments."}), 400
    available_days = selected_doctor.get("availability", "")
    if not re.search(r"24/7|daily", available_days, re.IGNORECASE) and not re.search(re.escape(appointment_date.strftime("%a")), available_days, re.IGNORECASE):
        return jsonify({"error": "The selected doctor is not available on that date."}), 400
    new_id = max([appointment.get("id", 0) for appointment in data["appointments"]], default=0) + 1
    data["appointments"].append({
        "id": new_id,
        "patientName": text_field(payload, "patientName"),
        "patientPhone": patient_phone,
        "patientEmail": patient_email,
        "department": department_id,
        "doctorId": doctor_id,
        "date": text_field(payload, "date"),
        "time": text_field(payload, "time"),
        "message": text_field(payload, "message"),
        "status": "pending"
    })
    write_data(data)
    return jsonify({"message": "Appointment received successfully.", "appointment": data["appointments"][-1]}), 201


@app.route("/api/contacts", methods=["GET"])
@admin_required
def get_contacts():
    data = read_data()
    return jsonify({"contacts": data.get("contacts", [])})


@app.route("/api/contacts", methods=["POST"])
def add_contact():
    if not request.is_json:
        return api_error("Send the enquiry as JSON.", 415)
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return api_error("The enquiry request is invalid. Please try again.", 400)

    name = clean_enquiry_field(payload.get("name"))
    email = clean_enquiry_field(payload.get("email")).lower()
    mobile = clean_enquiry_field(payload.get("mobile"))
    department_id = clean_enquiry_field(payload.get("department"))
    subject = clean_enquiry_field(payload.get("subject"))
    message = clean_enquiry_field(payload.get("message") or payload.get("query"))
    submission_id = clean_enquiry_field(payload.get("submissionId"))

    if not all((name, email, mobile, department_id, subject, message)):
        return api_error("Please complete all enquiry fields.", 422)
    if len(name) > 120 or len(email) > 254 or len(mobile) > 30 or len(subject) > 160 or len(message) > 5000:
        return api_error("One or more fields exceed the allowed length.", 422)
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        return api_error("Enter a valid email address.", 422)
    normalized_mobile = re.sub(r"[\s()-]", "", mobile)
    if not re.fullmatch(r"\+?[0-9]{7,15}", normalized_mobile):
        return api_error("Enter a valid mobile number.", 422)
    if submission_id and not re.fullmatch(r"[A-Za-z0-9_-]{8,128}", submission_id):
        return api_error("The enquiry submission key is invalid. Please try again.", 422)

    try:
        with DATA_LOCK:
            data = read_data()
    except (OSError, json.JSONDecodeError, ValueError):
        app.logger.exception("Unable to read hospital data while submitting an enquiry.")
        return api_error("Unable to save your enquiry because the hospital data is temporarily unavailable.", 500)

    with DATA_LOCK:
        department = next(
            (item for item in data.get("departments", []) if item.get("id") == department_id),
            None
        )
        if not department:
            return api_error("Select a valid department.", 422)

        contacts = data.setdefault("contacts", [])
        submitted_fields = {
            "name": name,
            "email": email,
            "mobile": mobile,
            "departmentId": department_id,
            "subject": subject,
            "message": message,
        }
        if submission_id:
            existing = next(
                (item for item in contacts if item.get("submissionId") == submission_id),
                None
            )
            if existing:
                if not enquiry_fields_match(existing, submitted_fields):
                    return api_error("This submission key was already used. Please submit again.", 409)
                return enquiry_success_response(existing["enquiryId"], 200)

        current_time = datetime.now(timezone.utc)
        duplicate = recent_duplicate_enquiry(contacts, submitted_fields, current_time)
        if duplicate:
            return enquiry_success_response(duplicate["enquiryId"], 200)

        if contact_rate_limited(request.remote_addr or "unknown"):
            return api_error("Too many enquiries have been submitted. Please wait and try again.", 429)

        new_id = max(
            (item.get("id", 0) for item in contacts if isinstance(item.get("id"), int)),
            default=0
        ) + 1
        enquiry_id = f"ENQ-{new_id:03d}"
        contact = {
            "id": new_id,
            "enquiryId": enquiry_id,
            "submissionId": submission_id or None,
            "name": name,
            "email": email,
            "mobile": mobile,
            "departmentId": department_id,
            "department": department["name"],
            "subject": subject,
            "message": message,
            "createdAt": current_time.isoformat(timespec="seconds"),
            "status": "open",
        }
        contacts.append(contact)
        try:
            write_data(data)
        except (OSError, json.JSONDecodeError, ValueError):
            contacts.pop()
            app.logger.exception("Unable to save a submitted enquiry.")
            return api_error("We couldn't save your enquiry just now. Please try again later.", 500)

    return enquiry_success_response(enquiry_id, 201)


@app.route("/api/contacts/<int:contact_id>", methods=["PUT"])
@admin_required
def update_contact(contact_id):
    payload = json_payload()
    status = text_field(payload, "status")
    if status not in {"open", "resolved"}:
        return api_error("Choose a valid enquiry status.", 422)

    with DATA_LOCK:
        data = read_data()
        contact = next(
            (item for item in data.get("contacts", []) if item.get("id") == contact_id),
            None
        )
        if not contact:
            return api_error("Enquiry not found.", 404)
        contact["status"] = status
        write_data(data)

    return jsonify({
        "success": True,
        "message": "Enquiry status updated.",
        "data": {"enquiryId": contact.get("enquiryId"), "status": status}
    })


@app.route("/api/dashboard", methods=["GET"])
def dashboard_api():
    data = read_data()
    return jsonify({
        "counts": {
            "departments": len(data.get("departments", [])),
            "doctors": len(data.get("doctors", [])),
            "appointments": len(data.get("appointments", [])),
            "enquiries": len(data.get("contacts", []))
        },
        "recentAppointments": data.get("appointments", [])[-5:]
    })


@app.route("/api/appointments/<int:appointment_id>", methods=["PUT"])
def update_appointment(appointment_id):
    payload = json_payload()
    data = read_data()
    for appointment in data["appointments"]:
        if appointment["id"] == appointment_id:
            status = payload.get("status", "")
            if not isinstance(status, str) or status not in {"pending", "approved", "rejected"}:
                return jsonify({"error": "Status must be pending, approved, or rejected."}), 400
            appointment["status"] = status
            write_data(data)
            return jsonify({"message": "Appointment status updated.", "appointment": appointment})
    return jsonify({"error": "Appointment not found."}), 404


@app.route("/api/doctors/<int:doctor_id>", methods=["DELETE"])
def delete_doctor(doctor_id):
    data = read_data()
    original_len = len(data["doctors"])
    data["doctors"] = [doctor for doctor in data["doctors"] if doctor["id"] != doctor_id]
    if len(data["doctors"]) == original_len:
        return jsonify({"error": "Doctor not found."}), 404
    write_data(data)
    return jsonify({"message": "Doctor deleted successfully."})


@app.route("/api/departments/<department_id>", methods=["PUT"])
@admin_required
def update_department(department_id):
    payload = json_payload()
    name = text_field(payload, "name")
    description = text_field(payload, "description")
    if not name:
        return jsonify({"error": "Department name is required."}), 400
    data = read_data()
    department = next((item for item in data["departments"] if item["id"] == department_id), None)
    if not department:
        return jsonify({"error": "Department not found."}), 404
    if any(item["id"] != department_id and item["name"].casefold() == name.casefold() for item in data["departments"]):
        return jsonify({"error": "A department with that name already exists."}), 409
    department["name"] = name
    department["description"] = description or "General department care"
    write_data(data)
    return jsonify({"message": "Department updated successfully.", "department": department})


@app.route("/api/departments/<department_id>", methods=["DELETE"])
@admin_required
def delete_department(department_id):
    data = read_data()
    if not any(item["id"] == department_id for item in data["departments"]):
        return jsonify({"error": "Department not found."}), 404
    if any(item.get("departmentId") == department_id for item in data["doctors"]):
        return jsonify({"error": "Move or remove this department's doctors before deleting it."}), 409
    if any(item.get("department") == department_id for item in data["appointments"]):
        return jsonify({"error": "A department linked to an appointment cannot be deleted."}), 409
    data["departments"] = [item for item in data["departments"] if item["id"] != department_id]
    write_data(data)
    return jsonify({"message": "Department deleted successfully."})


if __name__ == "__main__":
    app.run(
        debug=os.environ.get("GK_DEBUG", "").lower() == "true",
        host=os.environ.get("GK_HOST", "127.0.0.1"),
        port=int(os.environ.get("GK_PORT", "5000")),
    )
