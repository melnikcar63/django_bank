from decimal import Decimal, InvalidOperation  # для работы с суммами и проверок

from django import forms  # для создания формы с полем "Сумма"
from django.contrib import admin, messages  # admin — регистрация моделей, messages — уведомления

from .models import BankAccount  # импорт нашей модели
from django import forms
from django.urls import path
from django.shortcuts import redirect, render
from django.contrib import messages
from decimal import Decimal



@admin.register(BankAccount)
class BankAccountAdmin(admin.ModelAdmin):
    list_display = ('owner', 'balance')


