from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    job_description = models.CharField(max_length=255, blank=True)

class Tweet(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    content = models.CharField(max_length=280)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username}: {self.content[:50]}'