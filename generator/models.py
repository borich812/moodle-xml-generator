from django.db import models
from django.contrib.auth.models import User


class AISettings(models.Model):
    name = models.CharField(max_length=100)
    api_key = models.TextField()
    base_url = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class GenerationHistory(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    lecture_text = models.TextField()

    model_name = models.CharField(
        max_length=100
    )

    question_type = models.CharField(
        max_length=100
    )

    xml_result = models.TextField()

    def __str__(self):
        return f"{self.user.username} - {self.created_at}"