from django.urls import path, include

from core import views

urlpatterns = [
    path("signup", views.SignupView.as_view(), name="signup")
]
