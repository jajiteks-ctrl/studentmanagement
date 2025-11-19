from django.db import models

# Create your models here.


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    Email = models.EmailField(unique=True)

    def __str__(self):

        return self.name

      
class User(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length = 100, default = "Unknown")

    def __str__(self):
        return self.name

class Profile(models.Model):
    age = models.IntegerField()
    bio = models.TextField()
    date_of_birth = models.DateField(null = True,blank = True)
    user = models.OneToOneField(User, on_delete = models.CASCADE)

    def __str__(self):

        return self.user.name             