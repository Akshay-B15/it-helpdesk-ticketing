from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import ResolutionNotesForm, TicketForm
from .models import Ticket
from django.views.decorators.http import require_http_methods
from django.core.exceptions import PermissionDenied
from django.contrib import messages


import logging
audit_logger = logging.getLogger('audit')


def is_agent(user):
    if user.groups.filter(name='Agent').exists():
        return True
    raise PermissionDenied

def is_employee(user):
    if user.groups.filter(name='Employee').exists():
        return True
    raise PermissionDenied


@login_required
@user_passes_test(is_employee)
def my_tickets(request):
    tickets = request.user.created_tickets.all()  
    return render(request, 'tickets/my_tickets.html', {'tickets': tickets})


@login_required
@user_passes_test(is_employee)
def create_ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            audit_logger.info("Ticket created: %s by %s", ticket.id, request.user.username)
            return redirect('my_tickets')
    else:
        form = TicketForm()
    return render(request, 'tickets/create_ticket.html', {'form': form})


@login_required
@user_passes_test(is_employee)
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, created_by=request.user)
    return render(request, 'tickets/ticket_detail.html', {'ticket': ticket})


@login_required
@user_passes_test(is_employee)
def edit_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, created_by=request.user, status='open')
    if request.method == 'POST':
        form = TicketForm(request.POST, instance=ticket)
        if form.is_valid():
            form.save()
            audit_logger.info("Ticket edited: %s by %s", ticket.id, request.user.username)
            return redirect('ticket_detail', ticket_id=ticket.id)
    else:
        form = TicketForm(instance=ticket)
    return render(request, 'tickets/edit_ticket.html', {'form': form, 'ticket': ticket})


@login_required
@user_passes_test(is_employee)
@require_http_methods(["POST"])
def approve_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, created_by=request.user, status='resolved')
    ticket.status = 'closed'
    ticket.save()
    audit_logger.info("Ticket approved: %s by %s", ticket.id, request.user.username)
    return redirect('ticket_detail', ticket_id=ticket.id)


@login_required
@user_passes_test(is_employee)
@require_http_methods(["POST"])
def reopen_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, created_by=request.user, status='resolved')
    ticket.status = 'open'
    ticket.save()
    audit_logger.info("Ticket reopened: %s by %s", ticket.id, request.user.username)
    return redirect('ticket_detail', ticket_id=ticket.id)


@login_required
@user_passes_test(is_agent)
def assigned_tickets(request):
    tickets = request.user.assigned_tickets.all()
    return render(request, 'tickets/assigned_tickets.html', {'tickets': tickets})


@login_required
@user_passes_test(is_agent)
def agent_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, assigned_to=request.user)
    if request.method == 'POST':
        form = ResolutionNotesForm(request.POST, instance=ticket)
        if form.is_valid() and ticket.status == 'in_progress':
            form.save()
            audit_logger.info("Resolution notes added for ticket: %s by %s", ticket.id, request.user.username)
        return redirect('agent_ticket', ticket_id=ticket.id)
    else:
        form = ResolutionNotesForm(instance=ticket)
    return render(request, 'tickets/agent_ticket.html', {'ticket': ticket, 'form': form})


@login_required
@user_passes_test(is_agent)
@require_http_methods(["POST"])
def start_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, assigned_to=request.user, status='open')
    ticket.status = 'in_progress'
    ticket.save()
    audit_logger.info("Ticket started: %s by %s", ticket.id, request.user.username)
    return redirect('agent_ticket', ticket_id=ticket.id)


@login_required
@user_passes_test(is_agent)
@require_http_methods(["POST"])
def resolve_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, assigned_to=request.user, status='in_progress')
    if not ticket.resolution_notes.strip():
        messages.error(request, "Cannot resolve ticket without resolution notes.")
        return redirect('agent_ticket', ticket_id=ticket.id) 
    ticket.status = 'resolved'
    ticket.save()
    audit_logger.info("Ticket resolved: %s by %s", ticket.id, request.user.username)
    return redirect('agent_ticket', ticket_id=ticket.id)


@login_required
def home(request):
    if request.user.groups.filter(name='Employee').exists():
        return redirect('my_tickets')
    elif request.user.groups.filter(name='Agent').exists():
        return redirect('assigned_tickets')
    elif request.user.is_staff:
        return redirect('admin:index')
    raise PermissionDenied