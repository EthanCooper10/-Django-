from django.shortcuts import render
from django.http import JsonResponse
from .models import Job, UserProfile
from .algorithms import match_jobs

def job_matching_view(request):
    if request.method == 'POST':
        user_profile = UserProfile.objects.get(user=request.user)
        matched_jobs = match_jobs(user_profile)
        return render(request, 'job_matching/match_results.html', {'matched_jobs': matched_jobs})
    return render(request, 'job_matching/recommendations.html')

def get_job_recommendations(request):
    user_profile = UserProfile.objects.get(user=request.user)
    recommendations = match_jobs(user_profile)
    return JsonResponse({'recommendations': recommendations})