import unittest

from app import app


class AdminThemeTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        with self.client.session_transaction() as session:
            session["admin_authenticated"] = True

    def test_admin_pages_share_the_theme_toggle_and_sidebar(self):
        for route in (
            "/admin",
            "/admin/doctors",
            "/admin/departments",
            "/admin/appointments",
            "/admin/enquiries",
        ):
            with self.subTest(route=route):
                response = self.client.get(route)
                html = response.get_data(as_text=True)

                self.assertEqual(response.status_code, 200)
                self.assertIn('id="themeToggle"', html)
                self.assertIn('id="adminSidebar"', html)

    def test_admin_login_uses_the_saved_theme_control(self):
        response = self.client.get("/admin/login")
        html = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn('id="themeToggle"', html)
        self.assertIn('id="themeToggleLabel"', html)

    def test_doctor_page_contains_admin_profile_and_edit_dialogs(self):
        response = self.client.get("/admin/doctors")
        html = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn('id="doctorProfileDialog"', html)
        self.assertIn('id="editDoctorProfile"', html)
        self.assertIn('id="doctorEditDialog"', html)


if __name__ == "__main__":
    unittest.main()
