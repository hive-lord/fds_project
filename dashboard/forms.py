from django import forms
from .models import StudentRecord


class RecordForm(forms.ModelForm):
    class Meta:
        model = StudentRecord
        fields = ['student_id', 'name', 'subject', 'study_hours', 'score', 'recorded_on']
        widgets = {'recorded_on': forms.DateInput(attrs={'type': 'date'})}


class ImportForm(forms.Form):
    file = forms.FileField(help_text='JSON array of records, up to 1 MB.')
