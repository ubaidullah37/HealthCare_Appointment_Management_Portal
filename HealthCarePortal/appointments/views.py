from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Appointment
from .serializers import AppointmentSerializer


# ──────────────────────────────────────────────
#  HTML Template Views (Parts 2, 3, 6, 8)
# ──────────────────────────────────────────────

DOCTORS = [
    {'name': 'Dr. Sarah Ahmed', 'specialty': 'Cardiologist', 'available': True,
     'icon': 'fa-heartbeat', 'color': '#e74c3c'},
    {'name': 'Dr. Ali Khan', 'specialty': 'Neurologist', 'available': True,
     'icon': 'fa-brain', 'color': '#9b59b6'},
    {'name': 'Dr. Fatima Noor', 'specialty': 'Dermatologist', 'available': False,
     'icon': 'fa-hand-sparkles', 'color': '#e67e22'},
    {'name': 'Dr. Usman Tariq', 'specialty': 'Orthopedic Surgeon', 'available': True,
     'icon': 'fa-bone', 'color': '#2ecc71'},
    {'name': 'Dr. Ayesha Malik', 'specialty': 'Pediatrician', 'available': True,
     'icon': 'fa-baby', 'color': '#3498db'},
    {'name': 'Dr. Hassan Raza', 'specialty': 'General Physician', 'available': True,
     'icon': 'fa-stethoscope', 'color': '#1abc9c'},
]


def home_view(request):
    """Render the homepage with services section."""
    return render(request, 'index.html')


def doctors_view(request):
    """Render the doctors listing page."""
    return render(request, 'doctors.html', {'doctors': DOCTORS})


def contact_view(request):
    """Render the contact page."""
    return render(request, 'contact.html')


def appointment_list_view(request):
    """List all appointments with search-by-name and filter-by-date (Part 8)."""
    appointments = Appointment.objects.all()

    search_query = request.GET.get('search', '')
    date_filter = request.GET.get('date', '')

    if search_query:
        appointments = appointments.filter(patient_name__icontains=search_query)
    if date_filter:
        appointments = appointments.filter(appointment_date=date_filter)

    return render(request, 'appointments.html', {
        'appointments': appointments,
        'search_query': search_query,
        'date_filter': date_filter,
        'doctors': DOCTORS,
    })


def appointment_create_view(request):
    """Handle creating a new appointment (CRUD - Create)."""
    if request.method == 'POST':
        try:
            Appointment.objects.create(
                patient_name=request.POST['patient_name'],
                email=request.POST['email'],
                doctor_name=request.POST['doctor_name'],
                appointment_date=request.POST['appointment_date'],
                symptoms=request.POST['symptoms'],
            )
            messages.success(request, 'Appointment booked successfully!')
        except Exception as e:
            messages.error(request, f'Error booking appointment: {e}')
    return redirect('appointment_list')


def appointment_update_view(request, pk):
    """Handle updating an existing appointment (CRUD - Update)."""
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        try:
            appointment.patient_name = request.POST['patient_name']
            appointment.email = request.POST['email']
            appointment.doctor_name = request.POST['doctor_name']
            appointment.appointment_date = request.POST['appointment_date']
            appointment.symptoms = request.POST['symptoms']
            appointment.save()
            messages.success(request, 'Appointment updated successfully!')
            return redirect('appointment_list')
        except Exception as e:
            messages.error(request, f'Error updating appointment: {e}')
    return render(request, 'appointment_form.html', {
        'appointment': appointment,
        'doctors': DOCTORS,
    })


def appointment_delete_view(request, pk):
    """Handle deleting an appointment (CRUD - Delete)."""
    appointment = get_object_or_404(Appointment, pk=pk)
    appointment.delete()
    messages.success(request, 'Appointment deleted successfully!')
    return redirect('appointment_list')


# ──────────────────────────────────────────────
#  REST API Views (Part 7)
# ──────────────────────────────────────────────

@api_view(['GET', 'POST'])
def api_appointments_list_create(request):
    """
    GET  /api/appointments/  → list all appointments
    POST /api/appointments/  → create a new appointment
    """
    if request.method == 'GET':
        appointments = Appointment.objects.all()
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = AppointmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def api_appointment_detail(request, pk):
    """
    GET    /api/appointments/<id>/  → retrieve one appointment
    PUT    /api/appointments/<id>/  → update an appointment
    DELETE /api/appointments/<id>/  → delete an appointment
    """
    try:
        appointment = Appointment.objects.get(pk=pk)
    except Appointment.DoesNotExist:
        return Response({'error': 'Appointment not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = AppointmentSerializer(appointment)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = AppointmentSerializer(appointment, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        appointment.delete()
        return Response({'message': 'Appointment deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
