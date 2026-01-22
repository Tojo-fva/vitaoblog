from django.db import models
from django.contrib.auth.models import User
# Create your models here.
from category.models import Categories


class Articles(models.Model):
    titre = models.CharField(max_length=255,null=True)
    contenu = models.TextField(null=True)
    creation = models.DateTimeField(auto_now_add = True,auto_now=False)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    category = models.ForeignKey(Categories,on_delete = models.CASCADE)
    def __str__(self):
        return self.titre


