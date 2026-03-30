from django.contrib.auth import get_user_model
from django.db import models
from food.models import Food
User = get_user_model()


class Meal(models.Model):
    MEAL_TYPES = [
        ("breakfast", "Breakfast"),
        ("lunch", "Lunch"),
        ("dinner", "Dinner"),
        ("snack", "Snack"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPES)
    date = models.DateField()

    def __str__(self):
        return f"{self.user} - {self.meal_type} - {self.date}"



class MealFood(models.Model):
    meal = models.ForeignKey("Meal", on_delete=models.CASCADE)
    food = models.ForeignKey(Food, on_delete=models.CASCADE)
    gram = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.food.name} - {self.gram} g"



