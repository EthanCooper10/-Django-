from django import forms
from .models import UserProfile

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['skills', 'salary_expectations', 'personal_info']
        widgets = {
            'skills': forms.TextInput(attrs={'placeholder': 'Enter your skills'}),
            'salary_expectations': forms.NumberInput(attrs={'placeholder': 'Enter your expected salary'}),
            'personal_info': forms.Textarea(attrs={'placeholder': 'Enter additional personal information'}),
        }