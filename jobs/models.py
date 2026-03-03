from django.db import models
from django.conf import settings
from company.models import CompanyProfile
from student.models import StudentProfile

class JobCategory(models.Model):
    """
    Job Categories like IT, Marketing, Finance etc.
    """
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    
    class Meta:
        verbose_name_plural = "Job Categories"
    
    def __str__(self):
        return self.name


class Job(models.Model):
    """
    Job Posting Model
    """
    JOB_TYPES = (
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('internship', 'Internship'),
        ('contract', 'Contract'),
    )
    
    EXPERIENCE_LEVELS = (
        ('fresher', 'Fresher'),
        ('1-2_years', '1-2 Years'),
        ('2-5_years', '2-5 Years'),
        ('5+_years', '5+ Years'),
    )
    
    # Relationships
    company = models.ForeignKey(CompanyProfile, on_delete=models.CASCADE, related_name='jobs')
    category = models.ForeignKey(JobCategory, on_delete=models.SET_NULL, null=True, related_name='jobs')
    
    # Job Details
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    responsibilities = models.TextField()
    requirements = models.TextField()
    preferred_skills = models.TextField(blank=True)
    
    # Job Type & Location
    job_type = models.CharField(max_length=20, choices=JOB_TYPES)
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVELS)
    location = models.CharField(max_length=200)
    
    # Salary
    salary_min = models.IntegerField(null=True, blank=True, help_text="Minimum salary in ₹")
    salary_max = models.IntegerField(null=True, blank=True, help_text="Maximum salary in ₹")
    
    # Vacancies
    vacancies = models.IntegerField(default=1)
    
    # Dates
    posted_date = models.DateTimeField(auto_now_add=True)
    last_date = models.DateField()
    is_active = models.BooleanField(default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-posted_date']
    
    def __str__(self):
        return f"{self.title} at {self.company.company_name}"
    
    def get_salary_range(self):
        """Return formatted salary range"""
        if self.salary_min and self.salary_max:
            return f"₹{self.salary_min} - ₹{self.salary_max}"
        elif self.salary_min:
            return f"From ₹{self.salary_min}"
        elif self.salary_max:
            return f"Upto ₹{self.salary_max}"
        return "Not Disclosed"
    
    def total_applications(self):
        """Return total number of applications for this job"""
        return self.applications.count()


class JobApplication(models.Model):
    """
    Job Application Model
    """
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('reviewed', 'Reviewed'),
        ('shortlisted', 'Shortlisted'),
        ('rejected', 'Rejected'),
        ('hired', 'Hired'),
    )
    
    # Relationships
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='applications')
    
    # Application Details
    applied_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Application Documents
    cover_letter = models.TextField()
    resume_used = models.FileField(upload_to='application_resumes/')
    
    # Additional Info
    expected_salary = models.CharField(max_length=50, blank=True, help_text="Expected salary in ₹")
    notice_period = models.CharField(max_length=50, blank=True, help_text="Notice period in days")
    
    # Company Actions
    company_notes = models.TextField(blank=True, help_text="Internal notes for company")
    interview_date = models.DateTimeField(null=True, blank=True)
    
    # Timestamps
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-applied_date']
        unique_together = ['job', 'student']  # Prevent duplicate applications
    
    def __str__(self):
        return f"{self.student.full_name} - {self.job.title}"
    
    def get_status_color(self):
        """Return Bootstrap color class for status"""
        status_colors = {
            'pending': 'warning',
            'reviewed': 'info',
            'shortlisted': 'success',
            'rejected': 'danger',
            'hired': 'primary',
        }
        return status_colors.get(self.status, 'secondary')


class SavedJob(models.Model):
    """
    Saved Jobs Model - Students can save jobs for later
    """
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='saved_jobs')
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='saved_by')
    saved_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-saved_date']
        unique_together = ['student', 'job']  # Prevent duplicate saves
    
    def __str__(self):
        return f"{self.student.full_name} saved {self.job.title}"