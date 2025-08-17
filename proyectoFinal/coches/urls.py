from django.urls import path
from . import views

urlpatterns = [
    path('lista/', views.lista_coches, name='lista_coches'),
]