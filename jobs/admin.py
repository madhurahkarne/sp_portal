from django.contrib import admin
from .models import JobCategory, Job, JobApplication, SavedJob

@admin.register(JobCategory)
class JobCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'location', 'job_type', 'is_active', 'posted_date']
    list_filter = ['job_type', 'experience_level', 'is_active', 'category']
    search_fields = ['title', 'company__company_name', 'location']
    prepopulated_fields = {'slug': ('title', 'company')}

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ['student', 'job', 'applied_date', 'status']
    list_filter = ['status']

@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ['student', 'job', 'saved_date']