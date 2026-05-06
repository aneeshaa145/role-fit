from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Resume, JobDescription, Analysis
from .serializers import ResumeSerializer

from .services import analyze_resume

class ResumeUploadView(APIView):
    def post(self, request):
        serializer = ResumeSerializer(data=request.data)

        if serializer.is_valid():
            resume = serializer.save()

            return Response({
                "message": "Resume uploaded successfully",
                "resume_id": resume.id
            })

        return Response(serializer.errors, status=400)
    
class AnalyzeView(APIView):
    def post(self, request):
        resume_id = request.data.get("resume_id")
        job_text = request.data.get("job_description")
        job_title = request.data.get("title", "Job Role")

        # 1. Get resume from DB
        try:
            resume = Resume.objects.get(id=resume_id)
        except Resume.DoesNotExist:
            return Response({"error": "Resume not found"}, status=404)

        # 2. Run NLP engine
        result = analyze_resume(resume.text, job_text)

        # 3. Save job
        job = JobDescription.objects.create(
            title=job_title,
            description=job_text
        )

        # 4. Save analysis result
        analysis = Analysis.objects.create(
            resume=resume,
            job=job,
            match_score=result["match_score"],
            matched_skills=", ".join(result["matched_skills"]),
            missing_skills=", ".join(result["missing_skills"]),
            suggestions=str(result["suggestions"])
        )

        # 5. Return response
        return Response({
            "analysis_id": analysis.id,
            "match_score": result["match_score"],
            "matched_skills": result["matched_skills"],
            "missing_skills": result["missing_skills"],
            "suggestions": result["suggestions"]
        })

