from django.db import models

# Create your models here.
class Quote(models.Model):
    name = models.CharField(max_length=100)
    quotes = models.TextField()

    def __str__(self):
        return f"{self.name}: {self.quotes[:30]}"