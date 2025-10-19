from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    company = models.ForeignKey('Company', on_delete=models.CASCADE)
    location = models.CharField(max_length=255)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    posted_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Company(models.Model):
    name = models.CharField(max_length=255)
    industry = models.CharField(max_length=255)
    website = models.URLField()

    def __str__(self):
        return self.name

class Skill(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class JobSkill(models.Model):
    job = models.ForeignKey(Job, related_name='skills', on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, related_name='jobs', on_delete=models.CASCADE)

    class Meta:
        unique_together = ('job', 'skill')

    def __str__(self):
        return f"{self.job.title} - {self.skill.name}"