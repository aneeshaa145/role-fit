import logging

from rest_framework import generics, status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Analysis, JobDescription, Resume
from .serializers import AnalysisSerializer, AnalyzeInputSerializer
from .services.analyzer import analyze_resume
from .services.resume_parser import extract_text_from_pdf

logger = logging.getLogger(__name__)

class ResumeUploadView(APIView):
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        uploaded_file = request.FILES.get("file")

        if not uploaded_file:
            return Response(
                {
                    "success": False,
                    "error": "No file uploaded"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        print("FILE RECEIVED:", uploaded_file.name)
        print("FILE SIZE:", uploaded_file.size)

        try:
            # Extract text from the uploaded PDF and save only the text
            text = extract_text_from_pdf(uploaded_file)

            print("EXTRACTED TEXT LENGTH:", len(text))
            print("FIRST 300 CHARS:", repr(text[:300]))

            # Save to database without any legacy file field
            resume = Resume.objects.create(text=text)

            print("RESUME SAVED WITH ID:", resume.id)

            return Response(
                {
                    "success": True,
                    "data": {
                        "resume_id": resume.id
                    }
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            import traceback
            traceback.print_exc()

            return Response(
                {
                    "success": False,
                    "error": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
class AnalyzeView(APIView):
    parser_classes = [JSONParser]

    def post(self, request):
        serializer = AnalyzeInputSerializer(data=request.data)

        if not serializer.is_valid():
            logger.warning('Analyze validation failed: %s', serializer.errors)
            return Response({
                'success': False,
                'data': None,
                'error': 'Invalid input data.',
                'details': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

        validated = serializer.validated_data
        resume_id = validated['resume_id']
        job_description = validated['job_description']
        title = validated.get('title', 'Job Role')

        try:
            resume = Resume.objects.get(id=resume_id)
        except Resume.DoesNotExist:
            logger.error('Analyze failed: Resume ID %s not found', resume_id)
            return Response({
                'success': False,
                'data': None,
                'error': 'Resume not found.'
            }, status=status.HTTP_404_NOT_FOUND)

        try:
            result = analyze_resume(resume.text, job_description)
        except Exception as exc:
            logger.exception('Analyze failed during AI processing')
            return Response({
                'success': False,
                'data': None,
                'error': 'Failed to analyze resume.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        try:
            job = JobDescription.objects.create(title=title, description=job_description)
            analysis = Analysis.objects.create(
                resume=resume,
                job=job,
                match_score=result['match_score'],
                matched_skills=result['matched_skills'],
                missing_skills=result['missing_skills'],
                suggestions=result['suggestions'],
            )

            logger.info('Analysis completed successfully: ID %s', analysis.id)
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
            logger.exception('Analyze failed during database save')
            return Response({
                'success': False,
                'data': None,
                'error': 'Failed to save analysis.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class HistoryView(generics.ListAPIView):
    queryset = Analysis.objects.select_related('resume', 'job').order_by('-created_at')
    serializer_class = AnalysisSerializer

