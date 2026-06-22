from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class UserRegisterForm(UserCreationForm):
    """Registration form with email field."""
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add CSS classes to all fields
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
            field.widget.attrs['placeholder'] = field.label


class UserProfileForm(forms.ModelForm):
    """Form for editing user profile details."""

    class Meta:
        model = UserProfile
        fields = ['bio', 'current_role', 'experience_level', 'interests']
        widgets = {
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Tell us a bit about yourself...'
            }),
            'current_role': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Student, Software Developer, Designer'
            }),
            'experience_level': forms.Select(attrs={
                'class': 'form-control',
            }),
            'interests': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'e.g., Machine Learning, Web Dev, Cloud Computing'
            }),
        }


class UserUpdateForm(forms.ModelForm):
    """Form for updating basic user info."""
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
