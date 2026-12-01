
from django import forms
from django.contrib.auth.models import User
from .models import Project


class ProjectForm(forms.ModelForm):

    class Meta:
        model = Project
        fields = ['title', 'description', 'technology']

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter project title'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe your project',
                'rows': 5
            }),
            'technology': forms.TextInput(attrs={
                'placeholder': 'Example: Python, Django, HTML, CSS'
            }),
        }


class ProjectAssignmentForm(forms.ModelForm):

    student = forms.ModelChoiceField(
        queryset=User.objects.filter(
            userprofile__role='student'
        ).order_by('username'),
        label='Assign to Student',
        empty_label='Select a student'
    )

    class Meta:
        model = Project
        fields = [
            'student',
            'title',
            'description',
            'technology'
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter project title'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Enter project description',
                'rows': 5
            }),
            'technology': forms.TextInput(attrs={
                'placeholder': 'Example: Python, Django, HTML, CSS'
            }),
        }
