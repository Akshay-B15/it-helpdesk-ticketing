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

        self.employee_1_ticket = Ticket.objects.create(
            title='Employee 1 Ticket',
            description='Description for employee 1 ticket',
            created_by=self.employee_1, assigned_to=self.agent,
            status='in_progress',
        )

    def test_logged_out_user_redirected_to_login(self):
        response = self.client.get(reverse('my_tickets'))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)

    def test_employee_cannot_view_other_employee_ticket(self):
        self.client.force_login(self.employee_2)
        response = self.client.get(reverse('ticket_detail', args=[self.employee_1_ticket.id]))
        self.assertEqual(response.status_code, 404)

    def test_employee_cannot_access_agent_pages(self):
        self.client.force_login(self.employee_1)
        response = self.client.get(reverse('assigned_tickets'))
        self.assertEqual(response.status_code, 403)

    def test_approve_rejects_get_requests(self):
        self.client.force_login(self.employee_1)
        response = self.client.get(reverse('approve_ticket', args=[self.employee_1_ticket.id]))
        self.assertEqual(response.status_code, 405)

    def test_agent_cannot_resolve_ticket_without_resolution_notes(self):
        self.client.force_login(self.agent)
        self.client.post(reverse('resolve_ticket', args=[self.employee_1_ticket.id]))
        self.employee_1_ticket.refresh_from_db()
        self.assertEqual(self.employee_1_ticket.status, 'in_progress')

    def test_script_in_a_title_is_shown_escaped(self):
        self.client.force_login(self.employee_1)
        Ticket.objects.create(title='<script>alert(1)</script>', created_by=self.employee_1, description='Test description')
        response = self.client.get(reverse('my_tickets'))
        self.assertNotContains(response, '<script>alert(1)</script>')
        self.assertContains(response, '&lt;script&gt;alert(1)&lt;/script&gt;')

    def test_extra_fields_are_ignored(self):
        self.client.force_login(self.employee_1)
        self.client.post(reverse('create_ticket'), {
            'title': 'Mass Assignment Test Ticket',
            'description': 'Test description',
            'created_by': self.employee_2.id,
            'status': 'closed',
            'priority': 'high',
        })
        ticket = Ticket.objects.get(title='Mass Assignment Test Ticket')
        self.assertEqual(ticket.created_by, self.employee_1)
        self.assertEqual(ticket.status, 'open')
        self.assertEqual(ticket.priority, 'medium')

    def test_one_agent_cannot_access_another_agent_pages(self):
        User = get_user_model()
        agent_2 = User.objects.create_user(username='agent2', password='StrongPassword123!')
        agent_2.groups.add(Group.objects.get(name='Agent'))
        ticket_2 = Ticket.objects.create(
            title='Agent 2 Ticket',
            description='Description for agent 2 ticket',
            created_by=self.employee_1, 
            assigned_to=agent_2, 
            status='in_progress',
        )

        self.client.force_login(self.agent)
        response = self.client.get(reverse('agent_ticket', args=[ticket_2.id]))
        self.assertEqual(response.status_code, 404)
        