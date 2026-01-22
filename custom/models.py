from django.db import models
from post.models import Articles
# Create your models here.

class Customs(models.Model):
    article = models.ForeignKey(Articles,on_delete=models.CASCADE)
    questions = models.CharField(max_length=255,null=True)
    answers = models.TextField(null=True)
