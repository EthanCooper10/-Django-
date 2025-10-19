from django.urls import path
from . import views

urlpatterns = [
    path('match/', views.match_jobs, name='match_jobs'),
    path('recommendations/', views.job_recommendations, name='job_recommendations'),
]