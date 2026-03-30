from django.urls import path
from . import views

urlpatterns = [
    path("admin-panel/products/", views.products, name="products"),
    path("admin-panel/products/<int:product_id>/", views.edit_product, name="edit_product"),
]