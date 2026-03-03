from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('profile/create/', views.create_student_profile, name='create_student_profile'),
    path('profile/edit/', views.edit_student_profile, name='edit_student_profile'),
    path('profile/view/', views.view_student_profile, name='view_student_profile'),
    path('profile/upload-resume/', views.upload_resume, name='upload_resume'),
    path('applications/', views.my_applications, name='my_applications'),
    path('saved-jobs/', views.saved_jobs, name='saved_jobs'),
    path('add-education/', views.add_education, name='add_education'),
    path('add-experience/', views.add_experience, name='add_experience'),
    path('delete-education/<int:id>/', views.delete_education, name='delete_education'),
    path('delete-experience/<int:id>/', views.delete_experience, name='delete_experience'),
]