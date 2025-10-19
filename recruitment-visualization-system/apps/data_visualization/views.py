from django.shortcuts import render
from django.http import JsonResponse
from .models import Job, Skill, Salary, Company
from .charts import generate_job_analysis_chart, generate_skill_analysis_chart, generate_salary_analysis_chart, generate_company_analysis_chart

def dashboard(request):
    return render(request, 'data_visualization/dashboard.html')

def job_analysis(request):
    job_data = Job.objects.all()
    chart = generate_job_analysis_chart(job_data)
    return render(request, 'data_visualization/job_analysis.html', {'chart': chart})

def skill_analysis(request):
    skill_data = Skill.objects.all()
    chart = generate_skill_analysis_chart(skill_data)
    return render(request, 'data_visualization/skill_analysis.html', {'chart': chart})

def salary_analysis(request):
    salary_data = Salary.objects.all()
    chart = generate_salary_analysis_chart(salary_data)
    return render(request, 'data_visualization/salary_analysis.html', {'chart': chart})

def company_analysis(request):
    company_data = Company.objects.all()
    chart = generate_company_analysis_chart(company_data)
    return render(request, 'data_visualization/company_analysis.html', {'chart': chart})