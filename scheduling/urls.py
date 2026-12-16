from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('schedule/', views.irrigation_schedule, name='irrigation-schedule'),
    path('weather/', views.weather_forecast, name='weather-forecast'),
    path('items/<int:item_id>/', views.detail, name='detail'),
    path('contact/', views.contact, name='contact'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('energy/', views.energy, name='energy'),
    path('sharing/', views.pump_sharing, name='pump-sharing'),
]