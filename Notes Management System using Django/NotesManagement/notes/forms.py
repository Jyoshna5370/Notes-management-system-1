from django import forms
from .models import DjangoNote, SQLNote, PythonNote


class DjangoNoteForm(forms.ModelForm):
    class Meta:
        model = DjangoNote
        fields = ['title', 'content']


class SQLNoteForm(forms.ModelForm):
    class Meta:
        model = SQLNote
        fields = ['title', 'content']


class PythonNoteForm(forms.ModelForm):
    class Meta:
        model = PythonNote
        fields = ['title', 'content']
