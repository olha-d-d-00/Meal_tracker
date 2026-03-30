from decimal import Decimal, InvalidOperation
from django.shortcuts import redirect, render
from food.models import Food
from .models import MealFood
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils import timezone
from .models import Meal


@login_required
def dashboard(request):
    today = timezone.localdate()

    meals = (
        Meal.objects
        .filter(user=request.user, date=today)
        .prefetch_related("mealfood_set__food")
        .order_by("id")
    )

    grouped_meals = {
        "breakfast": {
            "items": [],
            "totals": {
                "calories": Decimal("0.00"),
                "protein": Decimal("0.00"),
                "fat": Decimal("0.00"),
                "carbs": Decimal("0.00"),
            }
        },
        "lunch": {
            "items": [],
            "totals": {
                "calories": Decimal("0.00"),
                "protein": Decimal("0.00"),
                "fat": Decimal("0.00"),
                "carbs": Decimal("0.00"),
            }
        },
        "dinner": {
            "items": [],
            "totals": {
                "calories": Decimal("0.00"),
                "protein": Decimal("0.00"),
                "fat": Decimal("0.00"),
                "carbs": Decimal("0.00"),
            }
        },
        "snack": {
            "items": [],
            "totals": {
                "calories": Decimal("0.00"),
                "protein": Decimal("0.00"),
                "fat": Decimal("0.00"),
                "carbs": Decimal("0.00"),
            }
        },
    }

    daily_totals = {
        "calories": Decimal("0.00"),
        "protein": Decimal("0.00"),
        "fat": Decimal("0.00"),
        "carbs": Decimal("0.00"),
    }

    for meal in meals:
        meal_type_data = grouped_meals[meal.meal_type]

        for meal_food in meal.mealfood_set.all():
            food = meal_food.food
            grams = Decimal(str(meal_food.gram))

            calories = (Decimal(str(food.calorie_100_gram)) * grams) / Decimal("100")
            protein = (Decimal(str(food.protein_gram)) * grams) / Decimal("100")
            fat = (Decimal(str(food.fat_gram)) * grams) / Decimal("100")
            carbs = (Decimal(str(food.carbohydrate_gram)) * grams) / Decimal("100")

            meal_type_data["items"].append({
                "name": food.name,
                "grams": round(grams, 2),
                "calories": round(calories, 2),
                "protein": round(protein, 2),
                "fat": round(fat, 2),
                "carbs": round(carbs, 2),
            })

            meal_type_data["totals"]["calories"] += calories
            meal_type_data["totals"]["protein"] += protein
            meal_type_data["totals"]["fat"] += fat
            meal_type_data["totals"]["carbs"] += carbs

            daily_totals["calories"] += calories
            daily_totals["protein"] += protein
            daily_totals["fat"] += fat
            daily_totals["carbs"] += carbs

    for meal_type in grouped_meals:
        grouped_meals[meal_type]["totals"] = {
            "calories": round(grouped_meals[meal_type]["totals"]["calories"], 2),
            "protein": round(grouped_meals[meal_type]["totals"]["protein"], 2),
            "fat": round(grouped_meals[meal_type]["totals"]["fat"], 2),
            "carbs": round(grouped_meals[meal_type]["totals"]["carbs"], 2),
        }

    daily_totals = {
        "calories": round(daily_totals["calories"], 2),
        "protein": round(daily_totals["protein"], 2),
        "fat": round(daily_totals["fat"], 2),
        "carbs": round(daily_totals["carbs"], 2),
    }

    context = {
        "today": today,
        "grouped_meals": grouped_meals,
        "daily_totals": daily_totals,
    }

    return render(request, "dashboard.html", context)

@login_required
def activity(request):
    selected_date = request.GET.get("date")

    if selected_date:
        target_date = selected_date
    else:
        target_date = timezone.localdate()

    meals = (
        Meal.objects
        .filter(user=request.user, date=target_date)
        .prefetch_related("mealfood_set__food")
        .order_by("id")
    )

    grouped_meals = {
        "breakfast": {
            "items": [],
            "totals": {
                "calories": Decimal("0.00"),
                "protein": Decimal("0.00"),
                "fat": Decimal("0.00"),
                "carbs": Decimal("0.00"),
            }
        },
        "lunch": {
            "items": [],
            "totals": {
                "calories": Decimal("0.00"),
                "protein": Decimal("0.00"),
                "fat": Decimal("0.00"),
                "carbs": Decimal("0.00"),
            }
        },
        "dinner": {
            "items": [],
            "totals": {
                "calories": Decimal("0.00"),
                "protein": Decimal("0.00"),
                "fat": Decimal("0.00"),
                "carbs": Decimal("0.00"),
            }
        },
        "snack": {
            "items": [],
            "totals": {
                "calories": Decimal("0.00"),
                "protein": Decimal("0.00"),
                "fat": Decimal("0.00"),
                "carbs": Decimal("0.00"),
            }
        },
    }

    daily_totals = {
        "calories": Decimal("0.00"),
        "protein": Decimal("0.00"),
        "fat": Decimal("0.00"),
        "carbs": Decimal("0.00"),
    }

    for meal in meals:
        meal_type_data = grouped_meals[meal.meal_type]

        for meal_food in meal.mealfood_set.all():
            food = meal_food.food
            grams = Decimal(str(meal_food.gram))

            calories = (Decimal(str(food.calorie_100_gram)) * grams) / Decimal("100")
            protein = (Decimal(str(food.protein_gram)) * grams) / Decimal("100")
            fat = (Decimal(str(food.fat_gram)) * grams) / Decimal("100")
            carbs = (Decimal(str(food.carbohydrate_gram)) * grams) / Decimal("100")

            meal_type_data["items"].append({
                "name": food.name,
                "grams": round(grams, 2),
                "calories": round(calories, 2),
                "protein": round(protein, 2),
                "fat": round(fat, 2),
                "carbs": round(carbs, 2),
            })

            meal_type_data["totals"]["calories"] += calories
            meal_type_data["totals"]["protein"] += protein
            meal_type_data["totals"]["fat"] += fat
            meal_type_data["totals"]["carbs"] += carbs

            daily_totals["calories"] += calories
            daily_totals["protein"] += protein
            daily_totals["fat"] += fat
            daily_totals["carbs"] += carbs

    for meal_type in grouped_meals:
        grouped_meals[meal_type]["totals"] = {
            "calories": round(grouped_meals[meal_type]["totals"]["calories"], 2),
            "protein": round(grouped_meals[meal_type]["totals"]["protein"], 2),
            "fat": round(grouped_meals[meal_type]["totals"]["fat"], 2),
            "carbs": round(grouped_meals[meal_type]["totals"]["carbs"], 2),
        }

    daily_totals = {
        "calories": round(daily_totals["calories"], 2),
        "protein": round(daily_totals["protein"], 2),
        "fat": round(daily_totals["fat"], 2),
        "carbs": round(daily_totals["carbs"], 2),
    }

    return render(request, "activity.html", {
        "selected_date": target_date,
        "grouped_meals": grouped_meals,
        "daily_totals": daily_totals,
    })

@login_required
def create_meal(request):
    foods = Food.objects.all().order_by("name")

    if request.method == "POST":
        meal_type = request.POST.get("meal_type")
        date = request.POST.get("date")

        food_ids = request.POST.getlist("food_id[]")
        grams_list = request.POST.getlist("grams[]")

        allowed_meal_types = ["breakfast", "lunch", "dinner", "snack"]

        errors = []

        if meal_type not in allowed_meal_types:
            errors.append("Please select a valid meal type.")

        if not date:
            errors.append("Please select a date.")

        selected_items = []

        for food_id, grams in zip(food_ids, grams_list):
            if not food_id and not grams:
                continue

            if not food_id:
                errors.append("Each row must contain a product.")
                continue

            if not grams:
                errors.append("Each row must contain grams.")
                continue

            try:
                food = Food.objects.get(id=food_id)
            except Food.DoesNotExist:
                errors.append("One of the selected products does not exist.")
                continue

            try:
                grams_decimal = Decimal(grams)
            except (InvalidOperation, TypeError):
                errors.append(f"Invalid grams value for product {food.name}.")
                continue

            if grams_decimal <= 0:
                errors.append(f"Grams must be greater than 0 for product {food.name}.")
                continue

            selected_items.append({
                "food": food,
                "grams": grams
            })

        if not selected_items:
            errors.append("Add at least one product.")

        if errors:
            return render(request, "create_meal.html", {
                "foods": foods,
                "errors": errors,
                "submitted_meal_type": meal_type,
                "submitted_date": date,
                "submitted_items": [
                    {
                        "food_id": food_id,
                        "grams": grams
                    }
                    for food_id, grams in zip(food_ids, grams_list)
                ]
            })

        meal = Meal.objects.create(
            user=request.user,
            meal_type=meal_type,
            date=date
        )

        meal_food_objects = []
        for item in selected_items:
            meal_food_objects.append(
                MealFood(
                    meal=meal,
                    food=item["food"],
                    gram=item["grams"]
                )
            )

        MealFood.objects.bulk_create(meal_food_objects)

        return redirect("dashboard")

    return render(request, "create_meal.html", {
        "foods": foods
    })