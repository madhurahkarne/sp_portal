from django.core.management.base import BaseCommand
from jobs.models import JobCategory
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Create initial job categories'
    
    def handle(self, *args, **kwargs):
        categories = [
            'Information Technology',
            'Marketing',
            'Finance',
            'Human Resources',
            'Sales',
            'Design',
            'Data Science',
            'Engineering',
            'Healthcare',
            'Education',
            'Consulting',
            'Operations',
        ]
        
        for category in categories:
            obj, created = JobCategory.objects.get_or_create(
                name=category,
                slug=slugify(category)
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {category}'))
            else:
                self.stdout.write(f'Category already exists: {category}')
        
        self.stdout.write(self.style.SUCCESS('Successfully created all categories'))