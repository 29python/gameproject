from django.contrib import admin
from .models import Question, Choice, Score

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 2

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]

@admin.register(Score)
class ScoreAdmin(admin.ModelAdmin):
    list_display = ('user', 'points', 'date')