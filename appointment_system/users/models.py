from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    name = models.CharField(max_length=100, blank=True)
    preferred_timezone = models.CharField(max_length=50, default='UTC')

    def __str__(self):
        return self.username
