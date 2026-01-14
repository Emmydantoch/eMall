from django.db import models

# Create your models here.
class Feature(models.Model):
    # icon: str
    # id: int
    # title: str
    # description: str
    description = models.TextField()
    icon = models.CharField(max_length=100)
    title = models.CharField(max_length=100)