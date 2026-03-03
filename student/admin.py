from django.contrib import admin
from .models import StudentProfile, StudentEducation, StudentExperience

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'user', 'college_name', 'course', 'graduation_year']
    list_filter = ['gender', 'year_of_study', 'graduation_year']
    search_fields = ['full_name', 'user__username', 'college_name', 'course']

@admin.register(StudentEducation)
class StudentEducationAdmin(admin.ModelAdmin):
    list_display = ['student', 'degree', 'institution', 'year']
    list_filter = ['year']

@admin.register(StudentExperience)
class StudentExperienceAdmin(admin.ModelAdmin):
    list_display = ['student', 'company_name', 'position', 'start_date', 'end_date', 'current']
    list_filter = ['current']