from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='job_list'),
    path('<slug:slug>/', views.job_detail, name='job_detail'),
    path('<slug:slug>/apply/', views.apply_job, name='apply_job'),
    path('<slug:slug>/save/', views.save_job, name='save_job'),
    path('<slug:slug>/unsave/', views.unsave_job, name='unsave_job'),
]