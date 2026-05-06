from django.urls import path
from .views import ResumeUploadView, AnalyzeView, HistoryView

urlpatterns = [
    path('upload/', ResumeUploadView.as_view(), name='upload'),
    path('analyze/', AnalyzeView.as_view(), name='analyze'),
    path('history/', HistoryView.as_view(), name='history'),
]