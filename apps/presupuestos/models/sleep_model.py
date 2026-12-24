from django.db import models

class SleepModel(models.Model):
    data = models.TextField(default="Estoy despierto!")