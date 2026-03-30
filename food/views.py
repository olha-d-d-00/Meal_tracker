from django.shortcuts import render, redirect, get_object_or_404
from .models import Food
from user.decorators import app_admin_required

@app_admin_required
def products(request):
    if request.method == "POST":
        name = request.POST.get("name")
        calorie_100_gram = request.POST.get("calorie_100_gram")
        protein_gram = request.POST.get("protein_gram")
        fat_gram = request.POST.get("fat_gram")
        carbohydrate_gram = request.POST.get("carbohydrate_gram")

        if name and calorie_100_gram and protein_gram and fat_gram and carbohydrate_gram:
            Food.objects.create(
                name=name,
                calorie_100_gram=calorie_100_gram,
                protein_gram=protein_gram,
                fat_gram=fat_gram,
                carbohydrate_gram=carbohydrate_gram,
            )
            return redirect("products")

    all_products = Food.objects.all().order_by("name")
    return render(request, "products.html", {"products": all_products})


@app_admin_required
def edit_product(request, product_id):
    product = get_object_or_404(Food, id=product_id)

    if request.method == "POST":
        product.name = request.POST.get("name")
        product.calorie_100_gram = request.POST.get("calorie_100_gram")
        product.protein_gram = request.POST.get("protein_gram")
        product.fat_gram = request.POST.get("fat_gram")
        product.carbohydrate_gram = request.POST.get("carbohydrate_gram")
        product.save()
        return redirect("products")

    return render(request, "product_edit.html", {"product": product})