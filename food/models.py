from django.db import models



class Food(models.Model):
    name = models.CharField(max_length=200)
    calorie_100_gram = models.IntegerField()
    fat_gram = models.IntegerField()
    protein_gram = models.IntegerField()
    carbohydrate_gram = models.IntegerField()
