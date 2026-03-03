from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    """
    Custom User Registration Form - फक्त Student साठी
    """
    email = forms.EmailField(
        required=True, 
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        })
    )
    
    username = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Choose a username'
        })
    )
    
    phone_number = forms.CharField(
        max_length=15, 
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control', 
            'placeholder': 'Phone number (optional)'
        })
    )
    
    # फक्त Student चा पर्याय
    user_type = forms.ChoiceField(
        choices=[('student', 'Student')],
        widget=forms.RadioSelect(attrs={
            'class': 'form-check-input'
        }),
        initial='student'
    )
    
    display_name = forms.CharField(
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Your full name (optional)'
        })
    )
    
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'display_name', 'phone_number', 'user_type', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs['class'] = 'form-control'
        self.fields['password1'].widget.attrs['placeholder'] = 'Enter password'
        self.fields['password2'].widget.attrs['class'] = 'form-control'
        self.fields['password2'].widget.attrs['placeholder'] = 'Confirm password'
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        
        if not email:
            raise forms.ValidationError('Email is required')
        
        try:
            user = CustomUser.objects.get(email=email)
            if user.email_verified:
                raise forms.ValidationError(
                    'This email is already registered with a verified account. '
                    'Please login or use a different email.'
                )
            else:
                return email
        except CustomUser.DoesNotExist:
            return email
        
        return email
    
    def clean_username(self):
        username = self.cleaned_data.get('username')
        
        if not username:
            raise forms.ValidationError('Username is required')
        
        return username
    
    def clean_phone_number(self):
        phone_number = self.cleaned_data.get('phone_number')
        
        if phone_number and not phone_number.replace('+', '').replace('-', '').isdigit():
            raise forms.ValidationError('Enter a valid phone number')
        
        return phone_number


class OTPVerificationForm(forms.Form):
    """
    OTP Verification Form
    """
    otp = forms.CharField(
        max_length=6,
        min_length=6,
        required=True,
        label='Enter OTP',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter 6-digit OTP',
            'pattern': '[0-9]{6}',
            'maxlength': '6',
            'autocomplete': 'off'
        })
    )
    
    def clean_otp(self):
        otp = self.cleaned_data.get('otp')
        
        if not otp:
            raise forms.ValidationError('OTP is required')
        
        if not otp.isdigit():
            raise forms.ValidationError('OTP must contain only digits')
        
        if len(otp) != 6:
            raise forms.ValidationError('OTP must be exactly 6 digits')
        
        return otp