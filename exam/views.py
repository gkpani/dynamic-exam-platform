from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Exam, Question, ExamAttempt, CandidateAnswer
from .serializers import ExamSerializer, ExamAttemptSerializer
from django.shortcuts import render

def exam_portal_view(request):
    return render(request, 'exam/exam_portal.html')

class StartExamView(APIView):
    def post(self, request, exam_id):
        exam = get_object_or_404(Exam, id=exam_id, is_active=True)
        attempt = ExamAttempt.objects.create(
            candidate=request.user,
            exam=exam,
            status='In_Progress'
        )
        return Response({
            'attempt_id': attempt.id,
            'exam': ExamSerializer(exam).data
        }, status=status.HTTP_201_CREATED)

class SubmitExamView(APIView):
    def post(self, request, attempt_id):
        attempt = get_object_or_404(ExamAttempt, id=attempt_id, candidate=request.user, status='In_Progress')
        answers_data = request.data.get('answers', [])  # Expecting: [{"question_id": 1, "selected_option": "A"}]

        total_score = 0
        max_possible_score = 0
        for ans in answers_data:
            question = get_object_or_404(Question, id=ans.get('question_id'))
            selected = ans.get('selected_option')
            is_correct = (selected == question.correct_option)

            CandidateAnswer.objects.create(
                attempt=attempt,
                question=question,
                selected_option=selected,
                is_correct=is_correct
            )

            if is_correct:
                total_score += float(question.marks)
            max_possible_score += float(question.marks)

        percentage = (total_score / max_possible_score * 100) if max_possible_score > 0 else 0
        is_passed = percentage >= float(attempt.exam.passing_score)

        attempt.end_time = timezone.now()
        attempt.score_obtained = total_score
        attempt.is_passed = is_passed
        attempt.status = 'Submitted'
        attempt.save()

        return Response({
            'attempt_id': attempt.id,
            'score_obtained': total_score,
            'percentage': round(percentage, 2),
            'is_passed': is_passed,
            'status': attempt.status
        }, status=status.HTTP_200_OK)
