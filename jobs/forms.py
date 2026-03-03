from django import forms
from .models import Job, JobApplication

class JobPostForm(forms.ModelForm):
    class Meta:
        model = Job
        exclude = ['company', 'slug', 'posted_date', 'created_at', 'updated_at', 'is_active']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 5, 'class': 'form-control'}),
            'responsibilities': forms.Textarea(attrs={'rows': 5, 'class': 'form-control'}),
            'requirements': forms.Textarea(attrs={'rows': 5, 'class': 'form-control'}),
            'preferred_skills': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'job_type': forms.Select(attrs={'class': 'form-control'}),
            'experience_level': forms.Select(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'salary_min': forms.NumberInput(attrs={'class': 'form-control'}),
            'salary_max': forms.NumberInput(attrs={'class': 'form-control'}),
            'vacancies': forms.NumberInput(attrs={'class': 'form-control'}),
            'last_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['cover_letter', 'expected_salary', 'notice_period']
        widgets = {
            'cover_letter': forms.Textarea(attrs={'rows': 5, 'class': 'form-control', 'placeholder': 'Write your cover letter here...'}),
            'expected_salary': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., ₹5,00,000 per annum'}),
            'notice_period': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 30 days'}),
        }