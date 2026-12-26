
from django import forms
from django.contrib.auth.models import User
from .models import PassengerProfile


class PassengerRegistrationForm(forms.Form):

    full_name = forms.CharField(max_length=100)

    email = forms.EmailField()

    phone = forms.CharField(max_length=15)

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(username=email).exists():
            raise forms.ValidationError("Email already registered.")

        return email

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")

        return cleaned_data

    def save(self):
        full_name = self.cleaned_data['full_name']
        email = self.cleaned_data['email']
        phone = self.cleaned_data['phone']
        password = self.cleaned_data['password']

        name_parts = full_name.strip().split(maxsplit=1)

        user = User.objects.create_user(
            username=email,
            email=email,
            first_name=name_parts[0],
            last_name=name_parts[1] if len(name_parts) > 1 else '',
            password=password
        )

        PassengerProfile.objects.create(
            user=user,
            phone=phone
        )

        return user
