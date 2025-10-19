from django.urls import path
from . import views

urlpatterns = [
    path('skills/', views.skills_view, name='skills'),
    path('salary-expectations/', views.salary_expectations_view, name='salary_expectations'),
    path('personal-info/', views.personal_info_view, name='personal_info'),
]