import unittest

import app as hospital


class DoctorPortraitTests(unittest.TestCase):
    def test_legacy_randomuser_images_migrate_by_doctor_id(self):
        data = {
            "doctors": [
                {"id": 1, "image": "https://randomuser.me/api/portraits/women/1.jpg"},
                {"id": 2, "image": ""},
                {"id": 32, "image": "https://randomuser.me/api/portraits/men/32.jpg"},
            ]
        }

        changed = hospital.normalize_doctor_images(data)

        self.assertTrue(changed)
        self.assertEqual(data["doctors"][0]["image"], "/doctor-portraits/doctor-1.jpg")
        self.assertEqual(data["doctors"][1]["image"], "/doctor-portraits/doctor-2.jpg")
        self.assertEqual(
            data["doctors"][2]["image"],
            "https://randomuser.me/api/portraits/men/32.jpg",
        )

    def test_custom_image_url_is_preserved(self):
        custom_image = "https://images.example.org/doctors/custom.jpg"
        data = {"doctors": [{"id": 1, "image": custom_image}]}

        changed = hospital.normalize_doctor_images(data)

        self.assertFalse(changed)
        self.assertEqual(data["doctors"][0]["image"], custom_image)

    def test_portrait_route_serves_allowlisted_image_and_rejects_other_names(self):
        client = hospital.app.test_client()

        response = client.get("/doctor-portraits/doctor-1.jpg")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data.startswith(b"\xff\xd8"))
        response.close()

        for filename in ("doctor-0.jpg", "doctor-32.jpg", "other.jpg"):
            with self.subTest(filename=filename):
                rejected = client.get(f"/doctor-portraits/{filename}")
                self.assertEqual(rejected.status_code, 404)


if __name__ == "__main__":
    unittest.main()
