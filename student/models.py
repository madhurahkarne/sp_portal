from django.db import models
from django.conf import settings

class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    full_name = models.CharField(max_length=100)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=(
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ))
    
    college_name = models.CharField(max_length=200)
    course = models.CharField(max_length=100)
    year_of_study = models.CharField(max_length=20)
    graduation_year = models.IntegerField()
    
    skills = models.TextField(help_text="Enter skills separated by commas")
    
    resume = models.FileField(upload_to='resumes/', null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    
    phone_number = models.CharField(max_length=15)
    alternate_email = models.EmailField(blank=True)
    address = models.TextField()
    
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    portfolio_url = models.URLField(blank=True)
    
    preferred_job_types = models.CharField(max_length=200, help_text="Full-time, Internship, etc.")
    preferred_locations = models.CharField(max_length=200)
    expected_salary = models.CharField(max_length=50, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name

class StudentEducation(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='education')
    degree = models.CharField(max_length=100)
    institution = models.CharField(max_length=200)
    year = models.IntegerField()
    percentage = models.FloatField()
    
    def __str__(self):
        return f"{self.student.full_name} - {self.degree}"

class StudentExperience(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='experience')
    company_name = models.CharField(max_length=200)
    position = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    current = models.BooleanField(default=False)
    description = models.TextField()
    
    def __str__(self):
        return f"{self.student.full_name} - {self.position} at {self.company_name}"