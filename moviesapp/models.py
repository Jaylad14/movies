from django.db import models

# Create your models here.
class movie(models.Model):
    movie_name = models.CharField(max_length=100)
    actor = models.CharField(max_length=100)
    actress = models.CharField(max_length=100)
    release_date = models.DateField()
    director = models.CharField(max_length=100)
    producer = models.CharField(max_length=100)
