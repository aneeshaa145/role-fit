from rest_framework import serializers
from .models import Resume, JobDescription, Analysis



class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = '__all__'
    
class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobDescription
        fields = '__all__'

class AnalysisSerializer(serializers.ModelSerializer):
    matched_skills = serializers.JSONField()
    missing_skills = serializers.JSONField()

    class Meta:
        model = Analysis
        fields = '__all__'

