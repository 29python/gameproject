from django.shortcuts import render, redirect
from django.contrib.auth import views as auth_views
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from .forms import SignUpForm

# サインアップ
def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            return render(request, "registration_complete.html", {"user": user})
    else:
        form = SignUpForm()
    return render(request, "signup.html", {"form": form})

# ログイン (Django標準LoginViewを利用)
class LoginView(auth_views.LoginView):
    template_name = "login.html"

# ログアウト (Django標準LogoutViewを利用)
class LogoutView(auth_views.LogoutView):
    template_name = "logout.html"

# パスワードリセット関連 (Django標準ビューを利用)
class PasswordResetView(auth_views.PasswordResetView):
    template_name = "password_reset.html"
    email_template_name = "password_reset_email.html"
    success_url = "/accounts/password_reset/done/"

class PasswordResetDoneView(auth_views.PasswordResetDoneView):
    template_name = "password_reset_done.html"

class PasswordResetConfirmView(auth_views.PasswordResetConfirmView):
    template_name = "password_reset_confirm.html"

class PasswordResetCompleteView(auth_views.PasswordResetCompleteView):
    template_name = "password_reset_complete.html"
