from django.urls import path


from . import views

# /dashboard
# /activity
# /create-meal

urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("activity/", views.activity, name="activity"),
    path("create_meal/", views.create_meal, name="create_meal"),
]

