from django.urls import path
from . import views

urlpatterns = [
    path("", views.fila_lista, name="fila_lista"),
    path("adicionar/", views.fila_adicionar, name="fila_adicionar"),
    path("<int:fila_id>/status/", views.fila_atualizar_status, name="fila_atualizar_status"),
]
