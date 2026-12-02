from django import forms
from .models import Ticket


class TicketForm(forms.ModelForm):
    description = forms.CharField(max_length=2000, widget=forms.Textarea, required=True)
    class Meta:
        model = Ticket
        fields = ['title', 'description']


class ResolutionNotesForm(forms.ModelForm):
    resolution_notes = forms.CharField(max_length=2000, widget=forms.Textarea, required=False)
    class Meta:
        model = Ticket
        fields = ['resolution_notes']