from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
def get_default_user():
    try:
        return get_user_model().objects.first().id
    except:
        return None
# Create your models here.
class task(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField()
    user=models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.title