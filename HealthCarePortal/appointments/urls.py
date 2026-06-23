from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('doctors/', views.doctors_view, name='doctors'),
    path('appointments/', views.appointment_list_view, name='appointment_list'),
    path('appointments/add/', views.appointment_create_view, name='appointment_create'),
    path('appointments/update/<int:pk>/', views.appointment_update_view, name='appointment_update'),
    path('appointments/delete/<int:pk>/', views.appointment_delete_view, name='appointment_delete'),
    path('contact/', views.contact_view, name='contact'),
]
