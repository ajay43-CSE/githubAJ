import base64
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import app as hospital


class DoctorManagementTests(unittest.TestCase):
    def setUp(self):
        self.original_data_file = hospital.DATA_FILE
        self.original_testing = hospital.app.testing
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_data_file = Path(self.temp_dir.name) / "hospital_data.json"
        shutil.copyfile(self.original_data_file, self.test_data_file)
        hospital.DATA_FILE = self.test_data_file
        hospital.app.testing = False
        self.client = hospital.app.test_client()
        self.uploaded_images = []
        with self.client.session_transaction() as session:
            session["admin_authenticated"] = True

    def tearDown(self):
        for image_path in self.uploaded_images:
            try:
                image_path.unlink()
            except FileNotFoundError:
                pass
        hospital.DATA_FILE = self.original_data_file
        hospital.app.testing = self.original_testing
        self.temp_dir.cleanup()

    def test_get_and_update_every_stored_doctor_and_publish_changes(self):
        initial_data = hospital.read_data()
        initial_doctors = initial_data["doctors"]
        initial_ids = [doctor["id"] for doctor in initial_doctors]

        for original in initial_doctors:
            doctor_id = original["id"]
            with self.subTest(doctor_id=doctor_id):
                fetched = self.client.get(f"/api/doctors/{doctor_id}")
                self.assertEqual(fetched.status_code, 200)
                self.assertEqual(fetched.get_json()["doctor"]["id"], doctor_id)

                updates = {
                    "name": f"{original['name']} edit check",
                    "departmentId": original["departmentId"],
                    "specialty": f"{original['specialty']} edit check",
                    "experience": f"{original['experience']} edit check",
                    "education": f"{original['education']} edit check",
                    "availability": original["availability"],
                    "consultationHours": "Tue-Sat, 10:00 AM-6:00 PM",
                    "bio": f"{original['bio']} edit check",
                    "consultation": f"{original['consultation']} edit check",
                    "location": f"Temporary test branch {doctor_id}",
                    "branch": f"Temporary test branch {doctor_id}",
                    "consultationFee": "1250.50",
                    "contactPhone": "+91 90000 00001",
                    "email": f"doctor{doctor_id}@example.test",
                    "languages": "English, Tamil",
                    "appointmentAvailability": doctor_id % 2 == 0,
                    "isActive": doctor_id % 3 != 0,
                }
                updated = self.client.put(f"/api/doctors/{doctor_id}", json=updates)
                self.assertEqual(updated.status_code, 200, updated.get_json())
                saved_doctor = updated.get_json()["doctor"]
                self.assertEqual(saved_doctor["id"], doctor_id)
                self.assertEqual(saved_doctor["image"], original["image"])
                for field, expected in updates.items():
                    self.assertEqual(saved_doctor[field], expected, field)

                stored_data = json.loads(self.test_data_file.read_text(encoding="utf-8"))
                stored_doctor = next(item for item in stored_data["doctors"] if item["id"] == doctor_id)
                self.assertEqual(stored_doctor, saved_doctor)

                public_catalog = self.client.get("/api/catalog").get_json()
                public_doctor = next(item for item in public_catalog["doctors"] if item["id"] == doctor_id)
                self.assertEqual(public_doctor, saved_doctor)

        stored_data = json.loads(self.test_data_file.read_text(encoding="utf-8"))
        self.assertEqual(len(stored_data["doctors"]), len(initial_doctors))
        self.assertEqual([doctor["id"] for doctor in stored_data["doctors"]], initial_ids)

    def test_partial_update_preserves_omitted_fields_and_rejects_unknown_doctor(self):
        doctor = hospital.read_data()["doctors"][0]
        response = self.client.put(f"/api/doctors/{doctor['id']}", json={"name": "Temporary partial update"})
        self.assertEqual(response.status_code, 200)
        updated = response.get_json()["doctor"]
        self.assertEqual(updated["name"], "Temporary partial update")
        self.assertEqual(updated["image"], doctor["image"])
        self.assertEqual(updated["specialty"], doctor["specialty"])

        missing = self.client.get("/api/doctors/999999")
        self.assertEqual(missing.status_code, 404)
        self.assertFalse(missing.get_json()["success"])

    def test_new_doctor_is_fetchable_by_id_and_available_in_public_catalog(self):
        initial_doctors = hospital.read_data()["doctors"]
        payload = {
            "name": "Temporary profile test doctor",
            "departmentId": hospital.read_data()["departments"][0]["id"],
            "specialty": "Test specialization",
            "experience": "5 years",
            "education": "MD",
            "availability": "Mon-Fri",
            "bio": "Temporary biography for profile testing.",
            "image": "https://profiles.example.test/temporary-doctor.jpg",
            "consultation": "Temporary consultation focus",
            "location": "Temporary test branch",
        }

        created = self.client.post("/api/doctors", json=payload)
        self.assertEqual(created.status_code, 201, created.get_json())
        doctor = created.get_json()["doctor"]
        self.assertEqual(doctor["id"], max(item["id"] for item in initial_doctors) + 1)

        fetched = self.client.get(f"/api/doctors/{doctor['id']}")
        self.assertEqual(fetched.status_code, 200)
        self.assertEqual(fetched.get_json()["doctor"], doctor)

        catalog = self.client.get("/api/catalog").get_json()
        self.assertIn(doctor, catalog["doctors"])

    def test_edit_requires_admin_authentication(self):
        with self.client.session_transaction() as session:
            session.clear()
        doctor_id = hospital.read_data()["doctors"][0]["id"]
        self.assertEqual(self.client.get(f"/api/doctors/{doctor_id}").status_code, 401)
        self.assertEqual(self.client.put(f"/api/doctors/{doctor_id}", json={"name": "Unauthorized"}).status_code, 401)

    def test_uploaded_image_is_previewable_from_static_route_and_replaced(self):
        doctor_id = hospital.read_data()["doctors"][0]["id"]
        png = base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
        )
        saved_urls = []
        for upload_number in range(2):
            response = self.client.put(
                f"/api/doctors/{doctor_id}",
                data={"imageFile": (io.BytesIO(png), f"doctor-{upload_number}.png")},
                content_type="multipart/form-data",
            )
            self.assertEqual(response.status_code, 200, response.get_json())
            saved_url = response.get_json()["doctor"]["image"]
            self.assertTrue(saved_url.startswith("/public/uploads/"))
            self.uploaded_images.append(hospital.BASE_DIR / "public" / "uploads" / Path(saved_url).name)
            image_response = self.client.get(saved_url)
            self.assertEqual(image_response.status_code, 200)
            image_response.close()
            saved_urls.append(saved_url)

        self.assertNotEqual(saved_urls[0], saved_urls[1])
        self.assertEqual(self.client.get(saved_urls[0]).status_code, 404)
        self.assertEqual(self.client.get(f"/api/doctors/{doctor_id}").get_json()["doctor"]["image"], saved_urls[1])


if __name__ == "__main__":
    unittest.main()
