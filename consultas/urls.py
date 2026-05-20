from django.urls import path
from . import views

urlpatterns = [
    path('<int:id>/', views.consultas, name='consultas'),
    path('stream_response/<int:id>', views.stream_response, name='stream_response'),
    path('chat/<int:id>', views.chat, name='chat'),
    path('gravacao/<int:id>', views.gravacao, name='gravacao'),
    path('gravacao/<int:id>/revisar/', views.marcar_revisado, name='marcar_revisado'),
    path('ver_referencias/<int:id>', views.ver_referencias, name='ver_referencias'),
    path('send_message/<int:id>', views.send_message, name='send_message'),
    path('chat-cmae/<int:id>/', views.chat_cmae, name='chat_cmae'),
    path('stream-cmae/<int:id>/', views.stream_response_cmae, name='stream_response_cmae'),
]
