from django.contrib import admin
from .models import CompanyProfile

@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'user', 'industry', 'city', 'country', 'verified']
    list_filter = ['industry', 'company_size', 'verified', 'city', 'country']
    search_fields = ['company_name', 'user__username', 'contact_email']