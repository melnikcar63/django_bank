from django.urls import path
from . import views
from .views import AccountListView
from .views import AccountListCreateView, AccountRetrieveUpdateDestroyView

urlpatterns = [
    path('home/', views.home, name='home'),
path('hello/', views.hello, name='hello'),
path('', views.home, name='home'),
path('accounts/', AccountListView.as_view(), name='account_list'),
path('api/accounts/', AccountListCreateView.as_view(), name='api_accounts'),
    path('api/accounts/<int:pk>/', AccountRetrieveUpdateDestroyView.as_view(), name='api_account_detail')
]
