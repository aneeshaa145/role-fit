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
    matched_skills = serializers.ListField(child=serializers.CharField(), read_only=True)
    missing_skills = serializers.ListField(child=serializers.CharField(), read_only=True)
    suggestions = serializers.JSONField(read_only=True)

    class Meta:
        model = Analysis
        fields = '__all__'


class AnalyzeInputSerializer(serializers.Serializer):
    resume_id = serializers.IntegerField(
        required=True,
        min_value=1,
        error_messages={
            'required': 'resume_id is required.',
            'min_value': 'resume_id must be a positive integer.',
        }
    )
    job_description = serializers.CharField(
        required=True,
        min_length=10,
        max_length=10000,
        error_messages={
            'required': 'job_description is required.',
            'min_length': 'job_description must be at least 10 characters long.',
            'max_length': 'job_description must not exceed 10000 characters.',
        }
    )
    title = serializers.CharField(
        required=False,
        default='Job Role',
        max_length=255,
        error_messages={
            'max_length': 'title must not exceed 255 characters.',
        }
    )

    def validate_resume_id(self, value):
        if not Resume.objects.filter(id=value).exists():
            raise serializers.ValidationError('Resume with the given ID does not exist.')
        return value

