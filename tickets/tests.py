from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from .models import Ticket


class TicketViewsTestCase(TestCase):

    def setUp(self):
        User = get_user_model()
        employee_group = Group.objects.create(name='Employee')
        agent_group = Group.objects.create(name='Agent')

        self.employee_1 = User.objects.create_user(username='employee1', password='StrongPassword123!')
        self.employee_1.groups.add(employee_group)

        self.employee_2 = User.objects.create_user(username='employee2', password='StrongPassword123!')
        self.employee_2.groups.add(employee_group)

        self.agent = User.objects.create_user(username='agent', password='StrongPassword123!')
        self.agent.groups.add(agent_group)

        self.employee_1_ticket = Ticket.objects.create(title='Employee 1 Ticket', description='Description for employee 1 ticket', created_by=self.employee_1)

    def test_logged_out_user_redirected_to_login(self):
        response = self.client.get(reverse('my_tickets'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

    def test_employee_cannot_view_other_employee_ticket(self):
        self.client.force_login(self.employee_2)
        response = self.client.get(reverse('ticket_detail', args=[self.employee_1_ticket.id]))
        self.assertEqual(response.status_code, 404)