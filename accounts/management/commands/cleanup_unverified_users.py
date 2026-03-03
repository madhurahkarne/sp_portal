from django.core.management.base import BaseCommand
from accounts.models import CustomUser, OTP
from datetime import datetime, timedelta

class Command(BaseCommand):
    help = 'Delete unverified users older than 10 minutes'
    
    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Cleaning up unverified users...'))
        
        time_threshold = datetime.now() - timedelta(minutes=10)
        
        unverified_users = CustomUser.objects.filter(
            email_verified=False,
            date_joined__lt=time_threshold
        )
        
        deleted_count = 0
        for user in unverified_users:
            OTP.objects.filter(user=user).delete()
            self.stdout.write(f"Deleting unverified user: {user.username} - {user.email}")
            user.delete()
            deleted_count += 1
        
        self.stdout.write(self.style.SUCCESS(f'Successfully deleted {deleted_count} unverified users'))