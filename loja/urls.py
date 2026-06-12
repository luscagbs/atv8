from django.urls import path
from .views import sobre_nos, lista_produtos


urlpatterns = [
    path('sobre/', sobre_nos, name='sobre'),
    path('produtos/', lista_produtos, name='produtos'),
]

