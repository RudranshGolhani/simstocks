from django.db import models
from django.contrib.auth.models import User

class Portfolio(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    balance=models.DecimalField(max_digits=12,decimal_places=2,default=10000)

def _str_(self):
    return f"{self.user.username}'s Portfolio"