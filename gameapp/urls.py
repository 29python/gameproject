from django.urls import path
from . import views

app_name = 'gameapp'

urlpatterns = [
    # トップページを index に変更
    path('', views.home_view, name='index'),

    path('quiz/', views.quiz_view, name='quiz'),
    path('submit_score/', views.submit_score_view, name='submit_score'),
    path('result/<int:score>/', views.result_view, name='result'),
    path('scoreboard/', views.scoreboard_view, name='scoreboard'),
    path('create_quiz/', views.create_quiz_view, name='create_quiz'),
    path('delete_question/<int:question_id>/', views.delete_question_view, name='delete_question'),
    path('reset_scoreboard/', views.reset_scoreboard_view, name='reset_scoreboard'),

    # 仮のユーザー登録ページ
    path('register/', views.register_view, name='register'),
    path('contact/',
         views.ContactView.as_view(),name='contact'),


]
