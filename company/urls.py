from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.company_dashboard, name='company_dashboard'),
    path('profile/create/', views.create_company_profile, name='create_company_profile'),
    path('profile/edit/', views.edit_company_profile, name='edit_company_profile'),
    path('jobs/', views.company_jobs, name='company_jobs'),
    path('applications/<int:job_id>/', views.view_applications, name='view_applications'),
    path('application/<int:application_id>/update-status/', views.update_application_status, name='update_application_status'),
]