# GK Hospital site

The public website is served by the existing Flask application. Its catalog and
appointment/enquiry requests are stored in `data/hospital_data.json`. This keeps
the current project easy to run locally without a separate database service.

## Tech Stack

- **Frontend:** HTML5, CSS3, and vanilla JavaScript
- **Backend:** Python 3 with Flask 3.0.3
- **Admin pages:** Flask-rendered Jinja templates with JavaScript
- **Data storage:** JSON file (`data/hospital_data.json`); no SQL database
- **API:** Flask JSON endpoints using the Fetch API from the website

## Run locally

From `admin-backend`, install the listed dependency and configure an administrator
account in the same PowerShell window:

```powershell
python -m pip install -r requirements.txt
$env:GK_ADMIN_USERNAME = "hospital-admin"
$securePassword = Read-Host "Choose an admin password" -AsSecureString
$plainPassword = [System.Net.NetworkCredential]::new("", $securePassword).Password
$env:GK_ADMIN_PASSWORD_HASH = python -c "import sys; from werkzeug.security import generate_password_hash; print(generate_password_hash(sys.argv[1]))" $plainPassword
$env:GK_SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
Remove-Variable plainPassword, securePassword
python app.py
```

For local development, the `data/admin_config.json` file supplies a persistent
administrator account and session key. Local starter credentials:

- Username: `hospital-admin`
- Password: `GKHospital@2026`

Change these before using the admin panel with real or sensitive data. This
development password must never be reused in production.

To start the site, run
`powershell -ExecutionPolicy Bypass -File .\start-local.ps1` from this folder.
The bypass applies only to this startup command. Keep the terminal open while
using the site, and press Ctrl+C when finished. If port 5000 is already in use,
close the other server window before starting it again.

Open `http://127.0.0.1:5000` for the public website and
`http://127.0.0.1:5000/admin` for the protected administration pages. Set an
administrator username and password using the first command above before
signing in.

For an HTTPS deployment, use a persistent random `GK_SECRET_KEY`, set
`GK_COOKIE_SECURE=true`, and run behind a production WSGI server and HTTPS
reverse proxy. Do not expose Flask's development server to the public internet.

## Updating sample content

Departments, doctor profiles, appointments, and enquiries are stored in
`data/hospital_data.json`. Doctor photos can be supplied as HTTPS URLs or uploaded
as JPG, PNG, or WebP files in the Doctors admin page (maximum request size: 5 MB).
The sample patient records in the JSON file are demonstration data and should be
removed before a real deployment.

### Doctor portrait assets

The bundled catalog uses local portraits at `/doctor-portraits/doctor-{id}.jpg`.
The filename is tied to the doctor's numeric ID; do not assign one portrait to
multiple doctors. The current bundled set covers IDs 1-31. When adding a doctor
without a bundled portrait, provide a unique HTTPS photo URL or upload a unique
JPG, PNG, or WebP image in the admin page. The app does not choose or reuse a
default portrait for new doctors.

Bundled portraits are illustrative Pexels stock photos, not photographs of the
named practitioners. Sources and the license reference are recorded in
`../doctor-portraits/credits.txt`; the doctor directory displays this disclosure.

Public enquiries are stored in the same `data/hospital_data.json` file (this
project does not use a separate SQL database). The contact form requires a name,
email, mobile number, department, subject, and message. Enquiries appear in the
admin dashboard and inbox, where they can be marked open or handled. Public
submissions are limited to five per IP address in a 15-minute window; retrying
the same submission key or an identical recent enquiry does not create a
duplicate. The in-process rate limit is intended as a basic safeguard; use a
shared proxy or rate-limit store when running multiple server workers.

`POST /api/contacts` returns JSON with `success`, `message`, and a top-level
`enquiryId` after the enquiry has been saved. It also includes
`data.enquiryId` for compatibility with existing clients. API errors return
JSON with `success: false` and a user-safe `message`.

Run the focused enquiry API regression tests from this folder with
`python -m unittest test_enquiry_api`.
