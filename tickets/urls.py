from django.urls import path
from . import views

urlpatterns = [
    path('', views.my_tickets, name='my_tickets'),
    path('create/', views.create_ticket, name='create_ticket'),
]