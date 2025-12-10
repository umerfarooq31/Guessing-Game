from django.urls import path
from . import views

urlpatterns = [
    path('', views.start_game, name='start_game'),
    path('play/<int:session_id>/', views.play_game, name='play_game'),
]