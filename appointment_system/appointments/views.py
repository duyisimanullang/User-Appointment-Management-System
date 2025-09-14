from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Appointment
from .forms import AppointmentForm
import pytz
from datetime import datetime

@login_required
def appointment_list(request):
    # Get appointments where current user is a participant
    appointments = request.user.appointments.filter(start__gte=timezone.now()).prefetch_related('participants')
    # Convert times to user's timezone
    user_tz = pytz.timezone(request.user.preferred_timezone)
    for appointment in appointments:
        appointment.start_local = appointment.start.astimezone(user_tz)
        appointment.end_local = appointment.end.astimezone(user_tz)
    return render(request, 'appointments/appointment_list.html', {'appointments': appointments})

@login_required
def create_appointment(request):
    error_message = None
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            start_date = form.cleaned_data['start_date']
            start_time = form.cleaned_data['start_time']
            end_date = form.cleaned_data['end_date']
            end_time = form.cleaned_data['end_time']
            user_tz = pytz.timezone(request.user.preferred_timezone)
            start_naive = datetime.combine(start_date, start_time)
            start = user_tz.localize(start_naive).astimezone(pytz.utc)
            end_naive = datetime.combine(end_date, end_time)
            end = user_tz.localize(end_naive).astimezone(pytz.utc)
            appointment = Appointment(
                title=form.cleaned_data['title'],
                description=form.cleaned_data['description'],
                creator=request.user,
                start=start,
                end=end
            )
            participants = list(form.cleaned_data['participants'])
            participants.append(request.user)
            # Check if all participants are in working hours
            if is_within_working_hours(appointment, participants):
                appointment.save()
                appointment.participants.set(participants)
                return redirect('appointments:appointment_list')
            else:
                error_message = "The appointment time is outside working hours (08:00 - 17:00) for one or more participants."
    else:
        form = AppointmentForm()

    return render(request, 'appointments/create_appointment.html', {'form': form, 'error_message': error_message})

def is_within_working_hours(appointment, participants=None):
    from .utils import is_within_working_hours as check_hours
    return check_hours(appointment, participants)
