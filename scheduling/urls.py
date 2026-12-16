from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('schedule/', views.irrigation_schedule, name='irrigation-schedule'),
    path('weather/', views.weather_forecast, name='weather-forecast'),
    path('items/<int:item_id>/', views.detail, name='detail'),
<<<<<<< HEAD
    path('contact/', views.contact, name='contact'),
]
=======
    path('items/<int:item_id>/<str:action>/', views.item_action, name='item-action'),
]
>>>>>>> 408f337 (I added new url/paths item with action for challenge task)
