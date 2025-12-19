from django.db import models
from django.contrib.auth.models import User
class Tone(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Summary(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='summaries', null=True, blank=True)
    original_text = models.TextField()
    summary_text = models.TextField()
    tone = models.ForeignKey(Tone, on_delete=models.SET_NULL, null=True, related_name='summaries')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Summary {self.pk} - {self.tone} ({self.created_at:%Y-%m-%d %H:%M})"
class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    rating = models.PositiveSmallIntegerField()
    comments = models.TextField()
    screenshot = models.FileField(upload_to='feedback_screenshots/', blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email}) - {self.rating}/5"
