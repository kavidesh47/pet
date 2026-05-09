from django.db import models

# Create your models here.
class product(models.Model):
    name=models.CharField(max_length=100)
    petname=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    phone_Number=models.IntegerField()
    Email=models.EmailField()


def __str__(self):
    return self.Name
