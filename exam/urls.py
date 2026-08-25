from django.urls import path
from .views import StartExamView, SubmitExamView, exam_portal_view

urlpatterns = [
    path('portal/', exam_portal_view, name='exam_portal'),
    path('start/<int:exam_id>/', StartExamView.as_view(), name='start_exam'),
    path('submit/<int:attempt_id>/', SubmitExamView.as_view(), name='submit_exam'),
]