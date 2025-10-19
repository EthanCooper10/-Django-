from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    personal_summary = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.username

class Skill(models.Model):
    user_profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='skills')
    skill_name = models.CharField(max_length=100)
    proficiency_level = models.IntegerField(choices=[(1, 'Beginner'), (2, 'Intermediate'), (3, 'Expert')])
    years_of_experience = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.skill_name} - {self.user_profile.user.username}"

class SalaryExpectation(models.Model):
    user_profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    min_salary = models.DecimalField(max_digits=10, decimal_places=2)
    max_salary = models.DecimalField(max_digits=10, decimal_places=2)
    expected_position = models.CharField(max_length=100)
    expected_city = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.expected_position} in {self.expected_city} - {self.user_profile.user.username}"