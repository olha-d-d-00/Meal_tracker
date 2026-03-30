from django.db import models


class DailyGoal(models.Model):
    user_id = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    calorie_target = models.IntegerField() # цель пользователя в достижение калорий
    start_day = models.IntegerField()