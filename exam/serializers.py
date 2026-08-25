from rest_framework import serializers
from .models import Exam, Question, ExamAttempt, CandidateAnswer

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ['id', 'question_text', 'option_a', 'option_b', 'option_c', 'option_d', 'marks']
        # Excluding 'correct_option' so candidates cannot view answer keys in API response

class ExamSerializer(serializers.ModelSerializer):
    questions = QuestionSerializer(many=True, read_only=True)

    class Meta:
        model = Exam
        fields = ['id', 'title', 'description', 'duration_minutes', 'passing_score', 'total_questions', 'questions']

class ExamAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamAttempt
        fields = ['id', 'candidate', 'exam', 'start_time', 'end_time', 'score_obtained', 'is_passed', 'status']