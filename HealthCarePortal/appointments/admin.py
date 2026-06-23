from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient_name', 'email', 'doctor_name', 'appointment_date')
    search_fields = ('patient_name', 'doctor_name', 'email')
    list_filter = ('doctor_name', 'appointment_date')
    ordering = ('-appointment_date',)
