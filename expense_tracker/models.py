from django.db import models

from django.contrib.auth.models import User

class userAcc(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    total_expense = models.FloatField(default=0)
    total_saving = models.FloatField(default=0)
    
    total = models.FloatField(default=0)
    
    def __str__(self):
        return self.user.username

# Create your models here.
# class Expense(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     title = models.CharField(max_length=100)
#     expense = models.IntegerField()

# class Savings(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     title = models.CharField(max_length=100)
#     savings = models.IntegerField()