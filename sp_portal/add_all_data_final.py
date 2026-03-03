import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sp_portal.settings')
django.setup()

from accounts.models import CustomUser
from company.models import CompanyProfile
from jobs.models import JobCategory, Job

def create_all_data():
    print("=" * 70)
    print("🚀 CREATING 10 CATEGORIES WITH 15 JOBS EACH (TOTAL 150 JOBS)")
    print("=" * 70)
    
    # ===========================================
    # 1. CREATE 10 CATEGORIES
    # ===========================================
    print("\n📁 STEP 1: Creating 10 Categories...")
    
    categories_list = [
        'Information Technology',
        'Marketing',
        'Finance',
        'Design',
        'Data Science',
        'Human Resources',
        'Sales',
        'Engineering',
        'Healthcare',
        'Education'
    ]
    
    categories = []
    for i, cat_name in enumerate(categories_list):
        cat, created = JobCategory.objects.get_or_create(
            name=cat_name,
            slug=cat_name.lower().replace(' ', '-')
        )
        categories.append(cat)
        if created:
            print(f"   ✅ {i+1}. {cat_name}")
        else:
            print(f"   ⏩ {i+1}. {cat_name} (already exists)")
    
    # ===========================================
    # 2. CREATE 10 DIFFERENT COMPANIES
    # ===========================================
    print("\n🏢 STEP 2: Creating 10 Different Companies...")
    
    companies_data = [
        {'name': 'Tech Mahindra', 'city': 'Pune', 'industry': 'IT'},
        {'name': 'Infosys', 'city': 'Bangalore', 'industry': 'IT'},
        {'name': 'Tata Consultancy Services', 'city': 'Mumbai', 'industry': 'IT'},
        {'name': 'Wipro', 'city': 'Bangalore', 'industry': 'IT'},
        {'name': 'Google India', 'city': 'Hyderabad', 'industry': 'IT'},
        {'name': 'Microsoft India', 'city': 'Bangalore', 'industry': 'IT'},
        {'name': 'Amazon India', 'city': 'Hyderabad', 'industry': 'E-commerce'},
        {'name': 'Flipkart', 'city': 'Bangalore', 'industry': 'E-commerce'},
        {'name': 'HDFC Bank', 'city': 'Mumbai', 'industry': 'Banking'},
        {'name': 'Reliance Industries', 'city': 'Mumbai', 'industry': 'Conglomerate'},
    ]
    
    # Create a main company user
    try:
        company_user = CustomUser.objects.get(email='company@example.com')
    except CustomUser.DoesNotExist:
        company_user = CustomUser.objects.create_user(
            username='company',
            email='company@example.com',
            password='company123',
            user_type='company',
            email_verified=True
        )
    
    companies = []
    for i, comp in enumerate(companies_data):
        company, created = CompanyProfile.objects.get_or_create(
            company_name=comp['name'],
            defaults={
                'user': company_user,
                'company_description': f'{comp["name"]} is a leading company in {comp["industry"]} sector.',
                'website': f'https://www.{comp["name"].lower().replace(" ", "")}.com',
                'industry': comp['industry'],
                'company_size': '500+',
                'contact_person': 'HR Manager',
                'contact_email': f'hr@{comp["name"].lower().replace(" ", "")}.com',
                'contact_phone': f'98765{random.randint(10000, 99999)}',
                'address': f'Main Office, {comp["city"]}',
                'city': comp['city'],
                'state': 'Maharashtra' if comp['city'] in ['Mumbai', 'Pune'] else 'Karnataka',
                'country': 'India',
                'pincode': '400001'
            }
        )
        companies.append(company)
        if created:
            print(f"   ✅ {i+1}. {comp['name']} ({comp['city']})")
        else:
            print(f"   ⏩ {i+1}. {comp['name']} (already exists)")
    
    # ===========================================
    # 3. CREATE 15 JOBS FOR EACH CATEGORY
    # ===========================================
    print("\n💼 STEP 3: Creating 15 Jobs for Each Category...")
    
    # Job titles for each category
    job_titles_by_category = {
        'Information Technology': [
            'Frontend Developer', 'Backend Developer', 'Full Stack Developer',
            'DevOps Engineer', 'Cloud Architect', 'System Administrator',
            'Network Engineer', 'Security Analyst', 'QA Tester',
            'Database Administrator', 'IT Project Manager', 'Software Developer',
            'Mobile App Developer', 'UI Developer', 'IT Support Specialist'
        ],
        'Marketing': [
            'Digital Marketing Manager', 'SEO Specialist', 'Social Media Manager',
            'Content Writer', 'Brand Manager', 'Marketing Analyst',
            'PR Manager', 'Email Marketing Specialist', 'Marketing Coordinator',
            'Market Research Analyst', 'Advertising Manager', 'Creative Director',
            'Marketing Intern', 'Social Media Intern', 'Content Writing Intern'
        ],
        'Finance': [
            'Financial Analyst', 'Accountant', 'Investment Banker',
            'Tax Consultant', 'Auditor', 'Finance Manager',
            'Risk Analyst', 'Credit Analyst', 'Financial Controller',
            'Payroll Manager', 'Treasury Analyst', 'Wealth Manager',
            'Finance Intern', 'Accounting Intern', 'Investment Intern'
        ],
        'Design': [
            'UI/UX Designer', 'Graphic Designer', 'Product Designer',
            'Web Designer', 'Motion Graphics Designer', 'Illustrator',
            'Brand Designer', 'Creative Designer', 'Design Manager',
            'Visual Designer', 'Art Director', 'Creative Lead',
            'Design Intern', 'UI/UX Intern', 'Graphic Design Intern'
        ],
        'Data Science': [
            'Data Scientist', 'Data Analyst', 'Machine Learning Engineer',
            'AI Engineer', 'Business Intelligence Analyst', 'Data Engineer',
            'Analytics Manager', 'Research Scientist', 'Data Architect',
            'Statistical Analyst', 'Data Visualization Specialist', 'Big Data Engineer',
            'Data Science Intern', 'Analytics Intern', 'ML Intern'
        ],
        'Human Resources': [
            'HR Manager', 'Recruitment Specialist', 'HR Generalist',
            'Talent Acquisition', 'HR Business Partner', 'Payroll Specialist',
            'Training Coordinator', 'Compensation Analyst', 'HR Assistant',
            'Employee Relations', 'HR Operations', 'HR Director',
            'HR Intern', 'Recruitment Intern', 'Talent Acquisition Intern'
        ],
        'Sales': [
            'Sales Manager', 'Business Development Executive', 'Account Executive',
            'Sales Representative', 'Regional Sales Manager', 'Key Account Manager',
            'Inside Sales', 'Sales Director', 'Sales Operations',
            'Territory Manager', 'Corporate Sales', 'Sales Consultant',
            'Sales Intern', 'Business Development Intern', 'Sales Associate'
        ],
        'Engineering': [
            'Civil Engineer', 'Mechanical Engineer', 'Electrical Engineer',
            'Chemical Engineer', 'Project Engineer', 'Site Engineer',
            'Structural Engineer', 'Production Engineer', 'Quality Engineer',
            'Automation Engineer', 'Design Engineer', 'Senior Engineer',
            'Engineering Intern', 'Mechanical Intern', 'Civil Intern'
        ],
        'Healthcare': [
            'Staff Nurse', 'Pharmacist', 'Medical Officer',
            'Lab Technician', 'Radiologist', 'Physiotherapist',
            'Dietitian', 'Hospital Administrator', 'Healthcare Assistant',
            'Medical Coder', 'Medical Representative', 'Healthcare Consultant',
            'Healthcare Intern', 'Nursing Intern', 'Pharmacy Intern'
        ],
        'Education': [
            'School Teacher', 'College Professor', 'Assistant Professor',
            'Curriculum Developer', 'Education Counselor', 'Online Tutor',
            'Special Educator', 'Principal', 'Vice Principal',
            'Academic Coordinator', 'Subject Matter Expert', 'Educational Technologist',
            'Dean of Academics', 'Teaching Intern', 'Education Intern'
        ]
    }
    
    locations = ['Mumbai', 'Pune', 'Bangalore', 'Hyderabad', 'Chennai', 'Delhi', 'Gurgaon', 'Noida']
    job_types = ['full_time', 'internship', 'part_time']
    exp_levels = ['fresher', '1-2_years', '2-5_years', '5+_years']
    
    total_created = 0
    total_existing = 0
    
    for category in categories:
        print(f"\n   📂 Category: {category.name}")
        cat_created = 0
        cat_existing = 0
        
        # Get job titles for this category
        titles = job_titles_by_category.get(category.name, [f'{category.name} Job {i+1}' for i in range(15)])
        
        for i, title in enumerate(titles[:15]):  # Ensure only 15 jobs
            # Pick random company
            company = random.choice(companies)
            
            # Pick random location
            location = random.choice(locations)
            
            # Determine job type based on title
            if 'Intern' in title:
                job_type = 'internship'
                exp = 'fresher'
                salary_min = random.randint(5000, 15000)
                salary_max = salary_min + random.randint(2000, 5000)
            else:
                job_type = random.choice(['full_time', 'full_time', 'full_time', 'internship'])  # More full_time
                exp = random.choice(exp_levels)
                if exp == 'fresher':
                    salary_min = random.randint(200000, 400000)
                    salary_max = salary_min + random.randint(100000, 200000)
                elif exp == '1-2_years':
                    salary_min = random.randint(350000, 600000)
                    salary_max = salary_min + random.randint(150000, 300000)
                elif exp == '2-5_years':
                    salary_min = random.randint(600000, 1000000)
                    salary_max = salary_min + random.randint(200000, 500000)
                else:
                    salary_min = random.randint(1000000, 1800000)
                    salary_max = salary_min + random.randint(300000, 700000)
            
            # Create unique slug
            base_slug = f"{title.lower().replace(' ', '-')}-{company.company_name.lower().replace(' ', '-')}-{i}"
            slug = base_slug
            
            # Check if job exists
            job, created = Job.objects.get_or_create(
                title=title,
                company=company,
                defaults={
                    'category': category,
                    'slug': slug,
                    'description': f"We are looking for a talented {title} to join our team at {company.company_name}. This role offers great career growth opportunities.",
                    'responsibilities': "• Develop and implement strategies\n• Collaborate with cross-functional teams\n• Deliver high-quality results\n• Meet project deadlines\n• Contribute to team goals",
                    'requirements': f"• {exp.replace('_', ' ')} experience in relevant field\n• Strong communication skills\n• Problem-solving ability\n• Team player\n• Relevant degree/certification",
                    'preferred_skills': 'Leadership, Communication, Problem Solving, Team Management, Time Management',
                    'job_type': job_type,
                    'experience_level': exp,
                    'location': location,
                    'salary_min': salary_min,
                    'salary_max': salary_max,
                    'vacancies': random.randint(1, 5),
                    'last_date': datetime.now().date() + timedelta(days=random.randint(15, 45)),
                    'is_active': True,
                    'posted_date': datetime.now() - timedelta(days=random.randint(1, 15))
                }
            )
            
            if created:
                cat_created += 1
                # Print only first few jobs to avoid clutter
                if i < 3 or i == 14:
                    time_ago = random.randint(1, 15)
                    print(f"      ✅ {title} at {company.company_name} ({location}) - {time_ago} days ago")
            else:
                cat_existing += 1
        
        print(f"      📊 {cat_created} new + {cat_existing} existing = {cat_created + cat_existing} jobs in {category.name}")
        total_created += cat_created
        total_existing += cat_existing
    
    # ===========================================
    # 4. FINAL SUMMARY
    # ===========================================
    print("\n" + "=" * 70)
    print(f"✅ SUCCESSFULLY COMPLETED!")
    print(f"   Categories: {len(categories)}")
    print(f"   Companies: {len(companies)}")
    print(f"   Total Jobs: {total_created + total_existing}")
    print(f"   New Jobs Created: {total_created}")
    print(f"   Existing Jobs: {total_existing}")
    print("=" * 70)
    print("\n📝 LOGIN CREDENTIALS:")
    print("   Student: student@example.com / student123 (if exists)")
    print("   Company: company@example.com / company123")
    print("\n🌐 Go to: http://127.0.0.1:8000/jobs/ to see all jobs")

if __name__ == '__main__':
    create_all_data()