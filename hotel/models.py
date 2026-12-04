from django.db import models
from django.contrib.auth.models import User


# PROGRAM 5 - Branch Model
class Branch(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    rooms = models.IntegerField()

    def __str__(self):
        return self.name


# PROGRAM 7 - User Profile Model
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_image = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.user.username
