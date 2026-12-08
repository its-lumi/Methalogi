from django.contrib import admin
from .models import Question


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("order", "image", "correct_answer", "difficulty")
    ordering = ("order",)
