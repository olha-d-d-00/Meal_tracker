from django.shortcuts import redirect, render, get_object_or_404
from django.contrib import auth
from django.contrib.auth import logout as auth_logout, get_user_model

from .decorators import app_admin_required, app_user_required

User = get_user_model()


def is_app_admin(user):
    return user.username == "User1"


def login(request):
    if request.method == "POST":
        user_login = request.POST.get("login")
        password = request.POST.get("password")

        user = auth.authenticate(
            request,
            username=user_login,
            password=password
        )

        if user is not None:
            auth.login(request, user)

            if is_app_admin(user):
                return redirect("/admin-panel/users/")

            return redirect("/main/dashboard/")

        return render(request, "login.html", {
            "error": "Invalid login or password"
        })

    return render(request, "login.html")


def register(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        user_login = request.POST.get("login")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=user_login).exists():
            return render(request, "register.html", {
                "error": "User with this login already exists"
            })

        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {
                "error": "User with this email already exists"
            })

        User.objects.create_user(
            username=user_login,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        return redirect("login")

    return render(request, "register.html")


def logout(request):
    auth_logout(request)
    return redirect("login")


@app_user_required
def profile(request):
    return render(request, "user_profile.html", {"profile_user": request.user})


@app_admin_required
def all_users(request):
    users = User.objects.all()
    return render(request, "users_list.html", {"users": users})


@app_admin_required
def user_view(request, user_id):
    profile_user = get_object_or_404(User, id=user_id)
    return render(request, "user_page_view.html", {"profile_user": profile_user})