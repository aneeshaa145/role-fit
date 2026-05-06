from django.db import models
from django.db.models import JSONField
# Create your models here.
class Resume(models.Model):
    file = models.FileField(upload_to='resumes/')
    text = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

class JobDescription(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Analysis(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    job = models.ForeignKey(JobDescription, on_delete=models.CASCADE)

    match_score = models.FloatField()
    matched_skills = models.TextField()
    missing_skills = models.TextField()
    suggestions = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)