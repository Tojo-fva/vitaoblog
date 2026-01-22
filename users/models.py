from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    avatar = models.FileField(upload_to="profiles/",null=True,default="profiles/default.png")
    description = models.TextField(null=True)

    def __str__(self):
        return u"Prolil de {0} avatar{1}".format(self.user.username,self.avatar)