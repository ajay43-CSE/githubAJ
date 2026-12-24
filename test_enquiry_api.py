import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import uuid

import app as hospital


class EnquiryApiTests(unittest.TestCase):
    def setUp(self):
        self.original_data_file = hospital.DATA_FILE
        self.original_testing = hospital.app.testing
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_data_file = Path(self.temp_dir.name) / "hospital_data.json"
        hospital.DATA_FILE = self.test_data_file
        hospital.ensure_data_file()
        hospital.app.testing = False
        hospital.CONTACT_RATE_ATTEMPTS.clear()
        self.client = hospital.app.test_client()

    def tearDown(self):
        hospital.DATA_FILE = self.original_data_file
        hospital.app.testing = self.original_testing
        self.temp_dir.cleanup()

    def valid_payload(self):
        return {
            "name": "Enquiry API Test",
            "email": "enquiry-test@example.com",
            "mobile": "+919876543210",
            "department": "cardiology",
            "subject": "API verification",
            "message": "Temporary isolated test submission",
            "submissionId": uuid.uuid4().hex,
        }

    def test_submission_is_persisted_and_visible_to_admin(self):
        response = self.client.post("/api/contacts", json=self.valid_payload())
        body = response.get_json()

        self.assertEqual(response.status_code, 201)
        self.assertEqual(body["success"], True)
        self.assertEqual(body["message"], "Your enquiry has been submitted successfully.")
        self.assertRegex(body["enquiryId"], r"^ENQ-\d{3,}$")
        self.assertEqual(body["data"]["enquiryId"], body["enquiryId"])

        stored_contacts = json.loads(self.test_data_file.read_text(encoding="utf-8"))["contacts"]
        self.assertEqual(stored_contacts[-1]["enquiryId"], body["enquiryId"])

        with self.client.session_transaction() as session:
            session["admin_authenticated"] = True
        admin_response = self.client.get("/api/contacts")
        self.assertEqual(admin_response.status_code, 200)
        self.assertEqual(admin_response.get_json()["contacts"][-1]["enquiryId"], body["enquiryId"])

    def test_retry_is_idempotent(self):
        payload = self.valid_payload()
        first = self.client.post("/api/contacts", json=payload)
        retry = self.client.post("/api/contacts", json=payload)

        self.assertEqual(first.status_code, 201)
        self.assertEqual(retry.status_code, 200)
        self.assertEqual(retry.get_json()["enquiryId"], first.get_json()["enquiryId"])
        self.assertEqual(len(json.loads(self.test_data_file.read_text(encoding="utf-8"))["contacts"]), 1)

    def test_invalid_fields_and_content_type_return_json_errors(self):
        empty = self.client.post("/api/contacts", json={})
        invalid_email_payload = self.valid_payload()
        invalid_email_payload["email"] = "not-an-email"
        invalid_email = self.client.post("/api/contacts", json=invalid_email_payload)
        invalid_mobile_payload = self.valid_payload()
        invalid_mobile_payload["mobile"] = "123"
        invalid_mobile = self.client.post("/api/contacts", json=invalid_mobile_payload)
        wrong_content_type = self.client.post("/api/contacts", data="{}")

        for response in (empty, invalid_email, invalid_mobile):
            self.assertEqual(response.status_code, 422)
            self.assertEqual(response.get_json()["success"], False)
            self.assertTrue(response.get_json()["message"])
        self.assertEqual(wrong_content_type.status_code, 415)
        self.assertEqual(wrong_content_type.get_json()["success"], False)

    def test_storage_failure_returns_json_500_without_success(self):
        with patch.object(hospital, "write_data", side_effect=OSError("storage unavailable")):
            response = self.client.post("/api/contacts", json=self.valid_payload())

        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.get_json()["success"], False)
        self.assertTrue(response.get_json()["message"])
        self.assertEqual(json.loads(self.test_data_file.read_text(encoding="utf-8"))["contacts"], [])

    def test_empty_contact_response_is_replaced_with_json_500(self):
        original_view = hospital.app.view_functions["add_contact"]
        hospital.app.view_functions["add_contact"] = lambda: ""
        try:
            response = self.client.post("/api/contacts", json=self.valid_payload())
        finally:
            hospital.app.view_functions["add_contact"] = original_view

        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.get_json()["success"], False)
        self.assertTrue(response.get_json()["message"])


if __name__ == "__main__":
    unittest.main()
