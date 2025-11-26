from django.test import TestCase
from django.contrib.auth.models import User
from .models import Question, Choice, Score

class QuizTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.question = Question.objects.create(text="テスト問題")
        self.choice1 = Choice.objects.create(question=self.question, text="選択肢1", is_correct=True)
        self.choice2 = Choice.objects.create(question=self.question, text="選択肢2", is_correct=False)

    def test_question_creation(self):
        self.assertEqual(self.question.text, "テスト問題")

    def test_choice_relation(self):
        self.assertEqual(self.choice1.question, self.question)

    def test_score_creation(self):
        score = Score.objects.create(user=self.user, points=5)
        self.assertEqual(score.points, 5)