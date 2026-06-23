from django.db import models


class Appointment(models.Model):
    patient_name = models.CharField(max_length=200)
    email = models.EmailField()
    doctor_name = models.CharField(max_length=200)
    appointment_date = models.DateField()
    symptoms = models.TextField()

    def __str__(self):
        return f"{self.patient_name} - Dr. {self.doctor_name} ({self.appointment_date})"

    class Meta:
        ordering = ['-appointment_date']
