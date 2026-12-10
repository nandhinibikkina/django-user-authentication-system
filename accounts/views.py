from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_http_methods

from .forms import LoginForm, SignUpForm


@require_http_methods(["GET", "POST"])
def auth_page(request):
    if request.user.is_authenticated:
        return redirect("accounts:account")

    active_tab = "login"
    login_form = LoginForm(request=request)
    signup_form = SignUpForm()

    if request.method == "POST":
        form_type = request.POST.get("form_type", "login")

        if form_type == "signup":
            active_tab = "signup"
            signup_form = SignUpForm(request.POST)
            if signup_form.is_valid():
                user = signup_form.save()
                login(request, user)
                messages.success(request, "Your account has been created. Welcome!")
                return redirect("accounts:account")
            messages.error(request, "Please check the signup details below.")
        else:
            active_tab = "login"
            login_form = LoginForm(request=request, data=request.POST)
            if login_form.is_valid():
                user = login_form.get_user()
                login(request, user)
                messages.success(request, "You are now logged in.")
                next_url = request.POST.get("next") or request.GET.get("next")
                if next_url and url_has_allowed_host_and_scheme(
                    next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
                ):
                    return redirect(next_url)
                return redirect("accounts:account")
            messages.error(request, "The username or password you entered is incorrect.")

    return render(request, "accounts/auth_forms.html", {
        "login_form": login_form,
        "signup_form": signup_form,
        "active_tab": active_tab,
        "next": request.GET.get("next", ""),
    })


@login_required
def account_page(request):
    return render(request, "accounts/account.html")


@require_http_methods(["POST"])
@login_required
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("accounts:auth")
