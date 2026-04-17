from django.urls import path
from . import views

urlpatterns = [
    path('', views.guest_list, name='guest_list'),
    path('add/', views.add_guest, name='add_guest'),
]