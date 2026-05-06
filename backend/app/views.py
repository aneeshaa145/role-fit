from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, JSONParser
import logging

from .models import Resume, JobDescription, Analysis
from .serializers import ResumeSerializer, AnalysisSerializer, AnalyzeInputSerializer
from .services.analyzer import analyze_resume
from .services.resume_parser import extract_text_from_pdf

logger = logging.getLogger(__name__)


class ResumeUploadView(APIView):
    parser_classes = [MultiPartParser]

    def post(self, request):
        file = request.FILES.get('file')

        if not file:
            logger.warning('Resume upload failed: No file received.')
            return Response({
                'success': False,
                'data': None,
                'error': 'No file provided.'
            }, status=status.HTTP_400_BAD_REQUEST)

        if not file.name.lower().endswith('.pdf'):
            logger.warning(f'Resume upload failed: Invalid file type {file.name}')
            return Response({
                'success': False,
                'data': None,
                'error': 'Only PDF files are supported.'
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            extracted_text = extract_text_from_pdf(file)
            resume = Resume.objects.create(file=file, text=extracted_text)
            serializer = ResumeSerializer(resume)
            logger.info(f'Resume uploaded successfully: ID {resume.id}')
            return Response({
                'success': True,
                'data': {
                    'resume_id': resume.id,
                    'file_url': resume.file.url
                },
                'error': None
            }, status=status.HTTP_201_CREATED)

        except ValueError as exc:
            logger.error(f'Resume upload failed: {str(exc)}')
            return Response({
                'success': False,
                'data': None,
                'error': str(exc)
            }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as exc:
            logger.error(f'Resume upload failed: {str(exc)}')
            return Response({
                'success': False,
                'data': None,
                'error': 'Failed to process resume upload.'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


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

