# Views for account registration, login, logout, profile, and JSON session status.
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST


def register_view(request):
    if request.user.is_authenticated:
        return redirect("accounts:profile")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            messages.error(request, "Username and password are required.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "That username is already taken.")
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
            )
            login(request, user)
            messages.success(request, f"Account created for {user.username}.")
            return redirect("accounts:profile")

    return render(
        request,
        "accounts/register.html",
        {
            "login_url": reverse("accounts:login"),
            "products_url": reverse("products:product_list"),
        },
    )


def login_view(request):
    if request.user.is_authenticated:
        return redirect("accounts:profile")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}.")
            next_url = request.POST.get("next") or request.GET.get("next")
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect("accounts:profile")
        messages.error(request, "Invalid username or password.")

    return render(
        request,
        "accounts/login.html",
        {
            "register_url": reverse("accounts:register"),
            "products_url": reverse("products:product_list"),
        },
    )


def logout_view(request):
    logout(request)
    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse({"ok": True, "authenticated": False, "message": "Logged out"})
    messages.info(request, "You have been logged out.")
    return redirect("accounts:login")


@login_required(login_url="accounts:login")
def profile_view(request):
    return render(
        request,
        "accounts/profile.html",
        {
            "account_user": request.user,
            "status_json_url": reverse("accounts:status_json"),
            "logout_url": reverse("accounts:logout"),
            "products_url": reverse("products:product_list"),
            "orders_url": reverse("orders:order_list"),
        },
    )


def status_json(request):
    if request.user.is_authenticated:
        return JsonResponse(
            {
                "ok": True,
                "authenticated": True,
                "user": {
                    "id": request.user.id,
                    "username": request.user.username,
                    "email": request.user.email,
                },
            }
        )
    return JsonResponse({"ok": True, "authenticated": False, "user": None})