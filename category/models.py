from django.db import models

# Create your models here.

class Categories(models.Model):
    titre = models.CharField(max_length=255)
    creation = models.DateTimeField(auto_now_add=True,auto_now=False)

    def __str__(self):
        return self.titre