from django.db import models

class products(models.Model):

    name = models.CharField(max_length=100)

    price = models.IntegerField()

    description = models.TextField()

    image = models.URLField()

    category = models.CharField(max_length=100)

    def __str__(self):
        return self.name