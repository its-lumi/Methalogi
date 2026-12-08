from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Question(models.Model):
    DIFFICULTY_CHOICES = [("Easy", "Easy"), ("Medium", "Medium"), ("Hard", "Hard")]

    order = models.PositiveIntegerField(
        unique=True, validators=[MinValueValidator(1), MaxValueValidator(100)]
    )                                                  # question number (1 to 100)
    image = models.FileField(upload_to="puzzles/")     # e.g. puzzles/question1.png
    correct_answer = models.IntegerField()             # stays only in the database
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"Question {self.order}"
