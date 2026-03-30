from django.urls import path

from . import views

# /login
# /register
# /logout
# /profile/
# /admin-panel/user/<user_id>
# /admin-panel/users/<int:user_id>


urlpatterns = [
    path("login/", views.login, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.logout, name="logout"),
    path("profile/", views.profile, name="profile"),
    path("admin-panel/users/", views.all_users, name="all_users"),
    path("admin-panel/users/<int:user_id>/", views.user_view, name="user_view")
]


