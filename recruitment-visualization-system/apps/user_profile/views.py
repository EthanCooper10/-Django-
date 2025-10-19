from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import SkillForm, SalaryExpectationForm, PersonalInfoForm
from .models import UserProfile

@login_required
def profile_view(request):
    user_profile = UserProfile.objects.get(user=request.user)
    return render(request, 'user_profile/profile.html', {'user_profile': user_profile})

@login_required
def skills_view(request):
    user_profile = UserProfile.objects.get(user=request.user)
    if request.method == 'POST':
        form = SkillForm(request.POST, instance=user_profile)
        if form.is_valid():
            form.save()
            return redirect('user_profile:profile')
    else:
        form = SkillForm(instance=user_profile)
    return render(request, 'user_profile/skills.html', {'form': form})

@login_required
def salary_expectations_view(request):
    user_profile = UserProfile.objects.get(user=request.user)
    if request.method == 'POST':
        form = SalaryExpectationForm(request.POST, instance=user_profile)
        if form.is_valid():
            form.save()
            return redirect('user_profile:profile')
    else:
        form = SalaryExpectationForm(instance=user_profile)
    return render(request, 'user_profile/salary_expectations.html', {'form': form})

@login_required
def personal_info_view(request):
    user_profile = UserProfile.objects.get(user=request.user)
    if request.method == 'POST':
        form = PersonalInfoForm(request.POST, instance=user_profile)
        if form.is_valid():
            form.save()
            return redirect('user_profile:profile')
    else:
        form = PersonalInfoForm(instance=user_profile)
    return render(request, 'user_profile/personal_info.html', {'form': form})