from django.test import SimpleTestCase


class SimpleTest(SimpleTestCase):
    def home_page_status_code(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def about_page_status_code(self):
        response = self.client.get('/about/')
        self.assertEqual(response.status_code, 200)

    def setings_page_status_code(self):
        response = self.client.get('/settings/')
        self.assertEqual(response.status_code, 200)

    def profile_page_status_code(self):
        response = self.client.get('/profile/')
        self.assertEqual(response.status_code, 200)
