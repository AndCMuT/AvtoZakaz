from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("register/", views.register, name="register"),
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name='logout'),
    path("cabinet/", views.cabinet, name="cabinet"),
    path("rent_car/", views.rent_car, name="rent_car")
]
