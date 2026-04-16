from django import forms 
from .models import Candidate


class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['resume_file']

