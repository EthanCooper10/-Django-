from django.db import models


class JobAnalysis(models.Model):
    job = models.ForeignKey(
        'job_matching.Job',
        on_delete=models.CASCADE,
        related_name='analysis_snapshots',
    )
    total_postings = models.IntegerField()
    average_salary = models.DecimalField(max_digits=10, decimal_places=2)
    skills_required = models.TextField()
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '职位分析'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{self.job.title} ({self.generated_at:%Y-%m-%d})"


class SkillAnalysis(models.Model):
    skill = models.ForeignKey(
        'job_matching.Skill',
        on_delete=models.CASCADE,
        related_name='analysis_snapshots',
    )
    demand_level = models.IntegerField()
    average_salary = models.DecimalField(max_digits=10, decimal_places=2)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '技能分析'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{self.skill.name} ({self.generated_at:%Y-%m-%d})"


class SalaryAnalysis(models.Model):
    job = models.ForeignKey(
        'job_matching.Job',
        on_delete=models.CASCADE,
        related_name='salary_snapshots',
    )
    salary_range_min = models.DecimalField(max_digits=10, decimal_places=2)
    salary_range_max = models.DecimalField(max_digits=10, decimal_places=2)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '薪资分析'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{self.job.title} ({self.generated_at:%Y-%m-%d})"


class CompanyAnalysis(models.Model):
    company = models.ForeignKey(
        'job_matching.Company',
        on_delete=models.CASCADE,
        related_name='analysis_snapshots',
    )
    total_postings = models.IntegerField()
    average_salary = models.DecimalField(max_digits=10, decimal_places=2)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '公司分析'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{self.company.name} ({self.generated_at:%Y-%m-%d})"