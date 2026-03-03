import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sp_portal.settings')
django.setup()

from django.core.mail import send_mail
from django.conf import settings

def test_email():
    print("=" * 50)
    print("EMAIL TEST")
    print("=" * 50)
    
    print(f"EMAIL_HOST_USER: {settings.EMAIL_HOST_USER}")
    print(f"EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
    
    try:
        send_mail(
            'SP_Portal Test Email',
            'ही एक टेस्ट ईमेल आहे. तुमची email configuration योग्य आहे.',
            settings.DEFAULT_FROM_EMAIL,
            [settings.EMAIL_HOST_USER],
            fail_silently=False,
        )
        print("\n✅ Test email sent successfully!")
        print("📧 Check your inbox (and spam folder)")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == '__main__':
    test_email()