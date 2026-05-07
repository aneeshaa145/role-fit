from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import JSONParser
import logging
from PyPDF2 import PdfReader
from io import BytesIO
from .models import Resume, JobDescription, Analysis
from .serializers import AnalysisSerializer, AnalyzeInputSerializer
from .services.analyzer import analyze_resume

logger = logging.getLogger(__name__)


class ResumeUploadView(APIView):
    def post(self, request):
        uploaded_file = request.FILES.get("file")

        if not uploaded_file:
            return Response({"error": "No file uploaded"}, status=400)

        try:
            pdf = PdfReader(BytesIO(uploaded_file.read()))
            text = ""

            for page in pdf.pages:
                text += page.extract_text() or ""

            resume = Resume.objects.create(text=text)

            return Response({
                "message": "Resume processed successfully",
                "resume_id": resume.id
            })

        except Exception as e:
            return Response({"error": str(e)}, status=400)


class AnalyzeView(APIView):
    parser_classes = [JSONParser]

    def post(self, request):
        serializer = AnalyzeInputSerializer(data=request.data)

        if not serializer.is_valid():
            logger.warning(f'Analyze validation failed: {serializer.errors}')
            return Response({
                'success': False,
                'data': None,
                'error': 'Invalid input data.',
                'details': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        resume_id = data['resume_id']
        job_text = data['job_description']
        job_title = data['title']

        try:
            resume = Resume.objects.get(id=resume_id)
        except Resume.DoesNotExist:
            logger.error(f'Analyze failed: Resume ID {resume_id} not found')
            return Response({
                'success': False,
                'data': None,
                'error': 'Resume not found.'
            }, status=status.HTTP_404_NOT_FOUND)

        try:
            result = analyze_resume(resume.text, job_text)
        except Exception as exc:
            logger.error(f'Analyze failed during AI processing: {str(exc)}')
            return Response({
                'success': False,
                'data': None,
                'error': 'Failed to analyze resume.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        try:
            job = JobDescription.objects.create(title=job_title, description=job_text)
            analysis = Analysis.objects.create(
                resume=resume,
                job=job,
                match_score=result['match_score'],
                matched_skills=result['matched_skills'],
                missing_skills=result['missing_skills'],
                suggestions=result['suggestions'],
            )
            logger.info(f'Analysis completed successfully: ID {analysis.id}')
            return Response({
                'success': True,
                'data': {
                    'analysis_id': analysis.id,
                    'match_score': result['match_score'],
                    'matched_skills': result['matched_skills'],
                    'missing_skills': result['missing_skills'],
                    'suggestions': result['suggestions'],
                },
                'error': None
            }, status=status.HTTP_200_OK)
        except Exception as exc:
            logger.error(f'Analyze failed during database save: {str(exc)}')
            return Response({
                'success': False,
                'data': None,
                'error': 'Failed to save analysis.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class HistoryView(generics.ListAPIView):
    queryset = Analysis.objects.select_related('resume', 'job').order_by('-created_at')
    serializer_class = AnalysisSerializer

