from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['comments', 'status']

        widgets = {
            'comments': forms.Textarea(attrs={
                'placeholder': 'Enter your feedback for the student',
                'rows': 5
            }),
            'status': forms.Select()
        }