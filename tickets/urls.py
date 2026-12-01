from django.urls import path
from . import views

urlpatterns = [
    path('', views.my_tickets, name='my_tickets'),
    path('home/', views.home, name='home'),
    path('create/', views.create_ticket, name='create_ticket'),
    path('assigned/', views.assigned_tickets, name='assigned_tickets'),
    path('assigned/<int:ticket_id>/', views.agent_ticket, name='agent_ticket'),
    path('assigned/<int:ticket_id>/start/', views.start_ticket, name='start_ticket'),
    path('assigned/<int:ticket_id>/resolve/', views.resolve_ticket, name='resolve_ticket'),
    path('<int:ticket_id>/', views.ticket_detail, name='ticket_detail'),
    path('<int:ticket_id>/edit/', views.edit_ticket, name='edit_ticket'),
    path('<int:ticket_id>/approve/', views.approve_ticket, name='approve_ticket'),
    path('<int:ticket_id>/reopen/', views.reopen_ticket, name='reopen_ticket'),
]