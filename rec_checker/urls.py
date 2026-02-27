from django.urls import path
from recorder import views

urlpatterns = [
    path('', views.index, name='home'),
    path('play_recording/<str:filename>/', views.play_recording, name='play_recording'),
    
]