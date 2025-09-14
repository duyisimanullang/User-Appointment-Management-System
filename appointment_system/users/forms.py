from django import forms
from django.contrib.auth import authenticate
from .models import User
import pytz

class RegisterForm(forms.ModelForm):
    TIMEZONE_CHOICES = [(tz, tz) for tz in pytz.common_timezones]

    preferred_timezone = forms.ChoiceField(choices=TIMEZONE_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'name', 'preferred_timezone']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Username already exists.")
        return username

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        if username:
            self.user, created = User.objects.get_or_create(username=username, defaults={'preferred_timezone': 'UTC'})
        return cleaned_data

class UserProfileForm(forms.ModelForm):
    TIMEZONE_CHOICES = [(tz, tz) for tz in pytz.common_timezones]

    preferred_timezone = forms.ChoiceField(choices=TIMEZONE_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))

    class Meta:
        model = User
        fields = ['name', 'preferred_timezone']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
        }
