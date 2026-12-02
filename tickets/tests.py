from django.test import TestCase
from django.urls import reverse

class TicketViewsTestCase(TestCase):
    def test_logged_out_user_redirected_to_login(self):
        response = self.client.get(reverse('my_tickets'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)