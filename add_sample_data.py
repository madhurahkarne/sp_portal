 
import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sp_portal.settings')
django.setup()

from django.contrib.auth import get_user_model
from accounts.models import CustomUser, OTP
from student.models import StudentProfile
from company.models import CompanyProfile
from jobs.models import JobCategory, Job, JobApplication, SavedJob

User = get_user_model()

def create_sample_data():
    print("=" * 50)
    print("📊 Sample Data Creation Started")
    print("=" * 50)
    
    # 1. Create Student User
    print("\n1. Creating Student User...")
    try:
        student_user = CustomUser.objects.get(email='student@example.com')
        print("   ⏩ Student user already exists")
    except CustomUser.DoesNotExist:
        student_user = CustomUser.objects.create_user(
            username='madhura',
            email='student@example.com',
            password='student123',
            user_type='student',
            display_name='Madhura Karne',
            phone_number='9876543210',
            email_verified=True
        )
        print("   ✅ Student user created: madhura")

    # 2. Create Student Profile
    print("\n2. Creating Student Profile...")
    profile, created = StudentProfile.objects.get_or_create(
        user=student_user,
        defaults={
            'full_name': 'Madhura Karne',
            'college_name': 'Pune University',
            'course': 'Computer Science',
            'year_of_study': '3rd Year',
            'graduation_year': 2025,
            'skills': 'Python, Django, JavaScript, HTML, CSS',
            'phone_number': '9876543210',
            'address': 'Pune, Maharashtra',
            'preferred_job_types': 'Full-time, Internship',
            'preferred_locations': 'Pune, Mumbai, Bangalore',
            'expected_salary': '₹5,00,000 - ₹8,00,000'
        }
    )
    if created:
        print("   ✅ Student Profile created")
    else:
        print("   ⏩ Student Profile already exists")

    # 3. Create Job Categories
    print("\n3. Creating Job Categories...")
    categories = [
        'Information Technology',
        'Marketing',
        'Finance',
        'Design',
        'Data Science'
    ]
    for cat_name in categories:
        category, created = JobCategory.objects.get_or_create(
            name=cat_name,
            defaults={'slug': cat_name.lower().replace(' ', '-')}
        )
        if created:
            print(f"   ✅ Category created: {cat_name}")

    # 4. Create Company
    print("\n4. Creating Company...")
    try:
        company_user = CustomUser.objects.get(email='company@example.com')
        print("   ⏩ Company user already exists")
    except CustomUser.DoesNotExist:
        company_user = CustomUser.objects.create_user(
            username='techcompany',
            email='company@example.com',
            password='company123',
            user_type='company',
            display_name='Tech Solutions Ltd',
            phone_number='9876543211',
            email_verified=True
        )
        print("   ✅ Company user created")

    # 5. Create Company Profile
    print("\n5. Creating Company Profile...")
    company_profile, created = CompanyProfile.objects.get_or_create(
        user=company_user,
        defaults={
            'company_name': 'Tech Solutions Ltd',
            'company_description': 'Leading technology company providing innovative solutions',
            'website': 'https://techsolutions.com',
            'industry': 'Information Technology',
            'company_size': '51-200',
            'contact_person': 'John Doe',
            'contact_email': 'hr@techsolutions.com',
            'contact_phone': '9876543211',
            'address': 'Mumbai, Maharashtra',
            'city': 'Mumbai',
            'state': 'Maharashtra',
            'country': 'India',
            'pincode': '400001'
        }
    )
    if created:
        print("   ✅ Company Profile created")
    else:
        print("   ⏩ Company Profile already exists")

    # 6. Create Jobs
    print("\n6. Creating Sample Jobs...")
    
    jobs_data = [
        {
            'title': 'Software Engineer Intern',
            'category': 'Information Technology',
            'description': 'Looking for passionate software engineering intern to join our dynamic team.',
            'responsibilities': 'Write clean code, participate in code reviews, learn new technologies',
            'requirements': 'Basic knowledge of Python, JavaScript, HTML/CSS',
            'preferred_skills': 'Django, React, MySQL',
            'job_type': 'internship',
            'experience_level': 'fresher',
            'location': 'Pune',
            'salary_min': 10000,
            'salary_max': 15000,
            'vacancies': 3,
            'last_date': datetime.now().date() + timedelta(days=30)
        },
        {
            'title': 'Junior Web Developer',
            'category': 'Information Technology',
            'description': 'Join our web development team to build amazing websites and applications.',
            'responsibilities': 'Develop and maintain web applications, collaborate with team',
            'requirements': '1-2 years experience in web development',
            'preferred_skills': 'Django, React, Bootstrap',
            'job_type': 'full_time',
            'experience_level': '1-2_years',
            'location': 'Mumbai',
            'salary_min': 400000,
            'salary_max': 600000,
            'vacancies': 2,
            'last_date': datetime.now().date() + timedelta(days=25)
        },
        {
            'title': 'Data Analyst Intern',
            'category': 'Data Science',
            'description': 'Analyze large datasets and create meaningful insights for business decisions.',
            'responsibilities': 'Data cleaning, analysis, visualization, reporting',
            'requirements': 'Knowledge of Python, SQL, statistics',
            'preferred_skills': 'Pandas, NumPy, Tableau',
            'job_type': 'internship',
            'experience_level': 'fresher',
            'location': 'Bangalore',
            'salary_min': 12000,
            'salary_max': 18000,
            'vacancies': 2,
            'last_date': datetime.now().date() + timedelta(days=20)
        },
        {
            'title': 'Marketing Intern',
            'category': 'Marketing',
            'description': 'Help create marketing campaigns and grow our brand presence.',
            'responsibilities': 'Social media management, content creation, campaign analysis',
            'requirements': 'Good communication skills, creativity',
            'preferred_skills': 'Social media marketing, content writing',
            'job_type': 'internship',
            'experience_level': 'fresher',
            'location': 'Mumbai',
            'salary_min': 8000,
            'salary_max': 12000,
            'vacancies': 2,
            'last_date': datetime.now().date() + timedelta(days=15)
        },
        {
            'title': 'Frontend Developer',
            'category': 'Design',
            'description': 'Create beautiful and responsive user interfaces.',
            'responsibilities': 'Convert designs to code, optimize performance',
            'requirements': 'HTML, CSS, JavaScript, React basics',
            'preferred_skills': 'Bootstrap, Tailwind, Figma',
            'job_type': 'full_time',
            'experience_level': '1-2_years',
            'location': 'Pune',
            'salary_min': 350000,
            'salary_max': 500000,
            'vacancies': 2,
            'last_date': datetime.now().date() + timedelta(days=30)
        }
    ]

    job_count = 0
    for job_info in jobs_data:
        try:
            category = JobCategory.objects.get(name=job_info['category'])
            slug = f"{job_info['title'].lower().replace(' ', '-')}-{company_profile.company_name.lower().replace(' ', '-')}"
            
            job, created = Job.objects.get_or_create(
                title=job_info['title'],
                company=company_profile,
                defaults={
                    'category': category,
                    'slug': slug,
                    'description': job_info['description'],
                    'responsibilities': job_info['responsibilities'],
                    'requirements': job_info['requirements'],
                    'preferred_skills': job_info['preferred_skills'],
                    'job_type': job_info['job_type'],
                    'experience_level': job_info['experience_level'],
                    'location': job_info['location'],
                    'salary_min': job_info['salary_min'],
                    'salary_max': job_info['salary_max'],
                    'vacancies': job_info['vacancies'],
                    'last_date': job_info['last_date'],
                    'is_active': True
                }
            )
            if created:
                job_count += 1
                print(f"   ✅ Job created: {job_info['title']}")
        except Exception as e:
            print(f"   ❌ Error creating job {job_info['title']}: {e}")

    print(f"\n   📊 Total {job_count} new jobs created")

    # 7. Create Sample Applications
    print("\n7. Creating Sample Applications...")
    jobs = Job.objects.all()[:3]  # पहिल्या 3 jobs साठी applications
    app_count = 0
    for job in jobs:
        application, created = JobApplication.objects.get_or_create(
            job=job,
            student=profile,
            defaults={
                'cover_letter': 'I am very interested in this position and believe my skills match your requirements.',
                'expected_salary': '₹15,000/month',
                'notice_period': '15 days',
                'status': random.choice(['pending', 'reviewed', 'shortlisted'])
            }
        )
        if created:
            app_count += 1
            print(f"   ✅ Application created for: {job.title}")

    print(f"\n   📊 Total {app_count} new applications created")

    # 8. Create Saved Jobs
    print("\n8. Creating Saved Jobs...")
    jobs_to_save = Job.objects.all()[2:4]  # 2 jobs save करा
    saved_count = 0
    for job in jobs_to_save:
        saved, created = SavedJob.objects.get_or_create(
            student=profile,
            job=job
        )
        if created:
            saved_count += 1
            print(f"   ✅ Job saved: {job.title}")

    print(f"\n   📊 Total {saved_count} jobs saved")

    print("\n" + "=" * 50)
    print("✅ Sample Data Creation Completed!")
    print("=" * 50)
    print("\n📝 Login Credentials:")
    print("   Student Email: student@example.com")
    print("   Student Password: student123")
    print("\n   Company Email: company@example.com")
    print("   Company Password: company123")

if __name__ == '__main__':
    create_sample_data()