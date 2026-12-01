from django import forms
from .models import Ticket


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['title', 'description']


class ResolutionNotesForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['resolution_notes']