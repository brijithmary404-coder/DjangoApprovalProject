from django.db import models

class Register(models.Model):

    username = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    otp = models.CharField(max_length=10, null=True, blank=True)
    approved = models.BooleanField(default=False)