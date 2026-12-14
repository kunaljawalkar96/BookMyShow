from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Data(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.IntegerField()
    


class Movies(models.Model):
    Name=models.CharField(max_length=100)
    Price=models.IntegerField()
    Image=models.URLField()
    Description=models.TextField()

    def __str__(self):
        return self.Name



class Movie_cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    movies=models.ForeignKey(Movies,on_delete=models.CASCADE)
    person_quantity=models.IntegerField(default=1)
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.movies.Name}"