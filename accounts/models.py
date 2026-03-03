from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

class CustomUser(AbstractUser):
    """
    Custom User Model - फक्त Student साठी
    """
    username = models.CharField(
        max_length=150,
        unique=False,  # ✅ Username UNIQUE नाही
        blank=True,
        help_text='Optional. 150 characters or fewer.'
    )
    
    email = models.EmailField(unique=True)  # ✅ Email UNIQUE आहे (login साठी)
    
    # Extra fields
    phone_number = models.CharField(max_length=15, blank=True)
    
    # ✅ फक्त Student चा पर्याय ठेवला, Company काढला
    user_type = models.CharField(
        max_length=10,
        choices=(
            ('student', 'Student'),
            # ('company', 'Company'),  # ❌ Company काढला
        ),
        default='student'
    )
    
    email_verified = models.BooleanField(default=False)
    display_name = models.CharField(max_length=150, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Email ला login credential बनवतो
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    def __str__(self):
        return f"{self.display_name or self.username} - {self.email}"


class OTP(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='otps')
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.user.username} - {self.otp}"