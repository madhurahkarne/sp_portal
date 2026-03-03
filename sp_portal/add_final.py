import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sp_portal.settings')
django.setup()

from accounts.models import CustomUser
from company.models import CompanyProfile
from jobs.models import JobCategory, Job

print("=" * 60)
print("ADDING 10 CATEGORIES AND 150 JOBS")
print("=" * 60)

# 1. Create 10 Categories
categories = [
    'Information Technology', 'Marketing', 'Finance', 'Design',
    'Data Science', 'Human Resources', 'Sales', 'Engineering',
    'Healthcare', 'Education'
]

cat_objects = []
for cat in categories:
    c, _ = JobCategory.objects.get_or_create(
        name=cat, 
        slug=cat.lower().replace(' ', '-')
    )
    cat_objects.append(c)
    print(f"✅ Category: {cat}")

# 2. Create Company User
user, _ = CustomUser.objects.get_or_create(
    username='company',
    defaults={
        'email': 'company@example.com',
        'password': 'company123',
        'user_type': 'company',
        'email_verified': True
    }
)

# 3. Create 10 Companies
companies_data = [
    {'name': 'Tech Mahindra', 'city': 'Pune'},
    {'name': 'Infosys', 'city': 'Bangalore'},
    {'name': 'TCS', 'city': 'Mumbai'},
    {'name': 'Wipro', 'city': 'Bangalore'},
    {'name': 'Google', 'city': 'Hyderabad'},
    {'name': 'Microsoft', 'city': 'Bangalore'},
    {'name': 'Amazon', 'city': 'Hyderabad'},
    {'name': 'Flipkart', 'city': 'Bangalore'},
    {'name': 'HDFC Bank', 'city': 'Mumbai'},
    {'name': 'Reliance', 'city': 'Mumbai'},
]

companies = []
for comp in companies_data:
    c, _ = CompanyProfile.objects.get_or_create(
        company_name=comp['name'],
        defaults={
            'user': user,
            'company_description': f'{comp["name"]} is a leading company',
            'website': f'https://{comp["name"].lower()}.com',
            'industry': 'IT',
            'city': comp['city'],
            'state': 'Maharashtra',
            'country': 'India'
        }
    )
    companies.append(c)
    print(f"✅ Company: {comp['name']}")

# 4. Create 15 Jobs per Category
locations = ['Mumbai', 'Pune', 'Bangalore', 'Hyderabad', 'Delhi']
total = 0

for cat in cat_objects:
    print(f"\n📁 {cat.name}:")
    for i in range(15):
        title = f"{cat.name} Job {i+1}"
        company = random.choice(companies)
        location = random.choice(locations)
        
        job, created = Job.objects.get_or_create(
            title=title,
            company=company,
            defaults={
                'category': cat,
                'description': f'Sample {cat.name} job',
                'requirements': 'Basic qualifications',
                'job_type': random.choice(['full_time', 'internship']),
                'experience_level': random.choice(['fresher', '1-2_years']),
                'location': location,
                'salary_min': random.randint(300000, 500000),
                'salary_max': random.randint(600000, 800000),
                'vacancies': 2,
                'last_date': datetime.now().date() + timedelta(days=30),
                'is_active': True
            }
        )
        if created:
            total += 1
            print(f"  ✅ {title} at {company.company_name}")
    
print(f"\n{'='*60}")
print(f"✅ TOTAL {total} JOBS CREATED SUCCESSFULLY!")
print(f"{'='*60}")
print("\n🌐 Now run: python manage.py runserver")