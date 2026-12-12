from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator
from django.forms import fields
from .models import User, Order


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    username = forms.CharField(
        label="Логин",
        min_length=6,
        max_length=20,
        validators=[
            RegexValidator(
                regex=r"\A[a-zA-Z0-9]+\Z", message="Допускаются латинские буквы и цифры"
            )
        ],
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            "username",
            "full_name",
            "phone",
            "email",
            "password1",
            "password2",
        )


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ("car", "payment_method", "take_method")

        labels = {"payment_method": "Способ оплаты", "take_method": "Способ получения"}
