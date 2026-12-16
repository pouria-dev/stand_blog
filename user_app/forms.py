""" Develop specific forms

 forms:

    -Login and register user
    -Dashboard user admin

 """
from django import forms
from django.contrib.auth import get_user_model
from django.forms import ValidationError

from user_app.models import User



class LoginForm(forms.Form):
    phone_number = forms.CharField(
        max_length=120,
        widget=forms.TextInput(attrs={
            'class': 'input100',
            'placeholder': 'Phone number',
        }),
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'input100',
            'placeholder': 'Password',
        }),
    )

    def clean(self):
        cleaned_data = super().clean()
        phone_number = cleaned_data.get('phone_number')
        password = cleaned_data.get('password')
        if phone_number and password:
            try:
                user = get_user_model().objects.get(phone_number=phone_number)
                if not user.check_password(password):
                    self.add_error('password','password is incorrect')
                else:
                    self.user = user
            except get_user_model().DoesNotExist:
                self.add_error('phone_number','phone number does not exist')

        return cleaned_data


class RegisterForm(forms.ModelForm):
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'input100',
            'placeholder': 'Confirm Password',
        }),
    )

    class Meta:
        model = get_user_model()
        fields = ('username', 'phone_number', 'email', 'password')

        widgets = {
            'username': forms.TextInput(attrs={'class': 'input100' , 'placeholder': 'Username'}),
            'phone_number': forms.TextInput(attrs={'class': 'input100', 'placeholder': 'Phone number'}),
            'email': forms.EmailInput(attrs={'class': 'input100' , 'placeholder': 'Email'}),
            'password': forms.PasswordInput(attrs={'class': 'input100' , 'placeholder': 'Password'}),
        }




    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].required = False


    def clean(self):
        clean_data = super().clean()
        password = clean_data.get('password')
        password2 = clean_data.get('password2')

        if password and password2 and password != password2:
            self.add_error('password2', 'Passwords must match')

        return clean_data


    def clean_username(self):
        user_name = self.cleaned_data.get('username')

        user = get_user_model().objects.filter(username=user_name).exists()

        if user :
            raise ValidationError('Username already taken')



        return user_name




class DashboardForm(forms.ModelForm):
    class Meta:
        model = get_user_model()
        fields = ('username' , 'email' , 'phone_number')


