from django.urls import path
from . import views

urlpatterns = [
    path('appointments/', views.api_appointments_list_create, name='api_appointment_list_create'),
    path('appointments/<int:pk>/', views.api_appointment_detail, name='api_appointment_detail'),
]
