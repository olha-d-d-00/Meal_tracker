from functools import wraps
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden


def is_app_admin(user):
    return user.username == "User1"


def app_admin_required(view_func):
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if is_app_admin(request.user):
            return view_func(request, *args, **kwargs)
        return HttpResponseForbidden("Forbidden")
    return wrapper


def app_user_required(view_func):
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not is_app_admin(request.user):
            return view_func(request, *args, **kwargs)
        return HttpResponseForbidden("Forbidden")
    return wrapper