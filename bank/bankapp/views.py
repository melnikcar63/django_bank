from django.shortcuts import render
from django.views.generic import ListView
from django.http import HttpResponse
from rest_framework import generics
from .models import BankAccount
from .serializers import BankAccountSerializer


def hello(request):
    return HttpResponse("Привет, Django!")


def home(request):
    context = {"name": "Иван", "balance": 1000}
    return render(request, "bankapp\home.html", context)

class AccountListView(ListView):
    model = BankAccount
    template_name = 'bankapp/account_list.html'  # путь к шаблону
    context_object_name = 'accounts'  # имя переменной в шаблоне

class AccountListCreateView(generics.ListCreateAPIView):
    queryset = BankAccount.objects.all()
    serializer_class = BankAccountSerializer

# Один объект + Обновление + Удаление
class AccountRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BankAccount.objects.all()
    serializer_class = BankAccountSerializer