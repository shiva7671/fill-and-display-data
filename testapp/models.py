from django.db import models


class MovieModel(models.Model):
    date=models.DateField()
    movie_name=models.CharField(max_length=60)
    hero=models.CharField(max_length=60)
    heroine=models.CharField(max_length=60)
    rating=models.IntegerField()

    def __str__(self):
        return f"{self.movie_name}"
    
