from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),

    path('login/', views.passenger_login, name='passenger_login'),

    path('dashboard/', views.passenger_dashboard, name='passenger_dashboard'),

    path('logout/', views.passenger_logout, name='passenger_logout'),

    # Live Bus Data API
    path('api/live-data/', views.live_bus_data, name='live_bus_data'),
]