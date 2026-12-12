from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    full_name = models.CharField(max_length=150, verbose_name="Полное имя")
    phone = models.CharField(max_length=20, verbose_name="Номер телефона")


class Car(models.Model):

    CAR_CLASS_CHOICES = [
        ('econom', "Эконом"),
        ('comfort', "Комфорт"),
        ('business', "Бизнес"),
    ]

    TYPE_CAR_CHOICES = [
        ('sedan', "Седан"),
        ('hatch', "Хэтчбек"),
        ('cross', "Кроссовер"),
        ('minivan', "Минивэн"),
    ]

    name = models.CharField(max_length=100, verbose_name="Название машины")
    car_class = models.CharField(max_length=20, verbose_name="Класс машины", choices=CAR_CLASS_CHOICES, default="comfort")
    type = models.CharField(max_length=50, verbose_name="Тип машины", choices=TYPE_CAR_CHOICES, default="sedan")


    class Meta:
        verbose_name = ("Машина")
        verbose_name_plural = ("Машины")

    def __str__(self):
        return self.name

class Order(models.Model):

    PAYMENT_METHOD_CHOICES = [
        ("cash", "При получении"),
        ("spb", "СБП"),
    ]

    TAKE_CAR_CHOICES = [
        ("self_drive", "Самовывоз"),
        ("deliver", "Доставка по адресу"),
    ]

    STATUS_CHOICES = [
        ("new", "Новая"),
        ("accepted", "Машина назначена"),
        ("completed", "Завершено"),
    ]

    user = models.ForeignKey(User, verbose_name=("Пользователь"), on_delete=models.CASCADE)
    car = models.ForeignKey(Car, verbose_name=("машина"), on_delete=models.PROTECT)
    date = models.DateTimeField(auto_now=True, auto_now_add=False)
    payment_method = models.CharField(choices=PAYMENT_METHOD_CHOICES, verbose_name='Способ оплаты', max_length=20)
    take_method = models.CharField(choices=TAKE_CAR_CHOICES, verbose_name="Способ получения", default="deliver", max_length=50)
    status = models.CharField(choices=STATUS_CHOICES, verbose_name="Статус заявки", max_length=20, default="new")
    review = models.TextField(blank=True)

    class Meta:
        verbose_name = ("Заявка")
        verbose_name_plural = ("Заявки")

    def __str__(self):
        return f'Заявка №{self.pk}'




