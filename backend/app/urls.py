from django.urls import path
from .views import ResumeUploadView, AnalyzeView

urlpatterns = [
    path('upload/', ResumeUploadView.as_view(), name='upload'),
    path('analyze/', AnalyzeView.as_view(), name='analyze'),
]