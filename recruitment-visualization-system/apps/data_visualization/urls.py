from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('job-analysis/', views.job_analysis, name='job_analysis'),
    path('skill-analysis/', views.skill_analysis, name='skill_analysis'),
    path('salary-analysis/', views.salary_analysis, name='salary_analysis'),
    path('company-analysis/', views.company_analysis, name='company_analysis'),
]