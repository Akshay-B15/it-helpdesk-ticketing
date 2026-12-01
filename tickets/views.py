from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import TicketForm
from .models import Ticket
from django.views.decorators.http import require_http_methods
from django.core.exceptions import PermissionDenied
# Create your views here.


def is_agent(user):
    return user.groups.filter(name='Agents').exists()
@login_required
def my_tickets(request):
    tickets = request.user.created_tickets.all()  
    return render(request, 'tickets/my_tickets.html', {'tickets': tickets})


@login_required
def create_ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            return redirect('my_tickets')
    else:
        form = TicketForm()
    return render(request, 'tickets/create_ticket.html', {'form': form})


@login_required
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, created_by=request.user)
    return render(request, 'tickets/ticket_detail.html', {'ticket': ticket})

@login_required
def edit_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, created_by=request.user, status='open')
    if request.method == 'POST':
        form = TicketForm(request.POST, instance=ticket)
        if form.is_valid():
            form.save()
            return redirect('ticket_detail', ticket_id=ticket.id)
    else:
        form = TicketForm(instance=ticket)
    return render(request, 'tickets/edit_ticket.html', {'form': form, 'ticket': ticket})

@login_required
@require_http_methods(["POST"])
def approve_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, created_by=request.user, status='resolved')
    ticket.status = 'closed'
    ticket.save()
    return redirect('ticket_detail', ticket_id=ticket.id)

@login_required
@require_http_methods(["POST"])
def reopen_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, created_by=request.user, status='resolved')
    ticket.status = 'open'
    ticket.save()
    return redirect('ticket_detail', ticket_id=ticket.id)

def is_agent(user):
    if user.groups.filter(name='Agent').exists():
        return True
    raise PermissionDenied


@login_required
@user_passes_test(is_agent)
def assigned_tickets(request):
    tickets = request.user.assigned_tickets.all()
    return render(request, 'tickets/assigned_tickets.html', {'tickets': tickets})