import pytz
from django.utils import timezone
from datetime import datetime, time

def convert_to_user_timezone(dt, user_timezone):
    user_tz = pytz.timezone(user_timezone)
    return dt.astimezone(user_tz)

def is_within_working_hours(appointment, participants=None):
    working_start = time(8, 0)  # 8:00 AM
    working_end = time(17, 0)   # 5:00 PM
    
    if participants is None:
        participants = appointment.participants.all()
    
    for participant in participants:
        # Convert appointment time to participant's timezone
        participant_tz = pytz.timezone(participant.preferred_timezone)
        start_local = appointment.start.astimezone(participant_tz)
        end_local = appointment.end.astimezone(participant_tz)
        
        # Check if start and end times are within working hours
        if (start_local.time() < working_start or 
            end_local.time() > working_end or
            start_local.date() != end_local.date()):
            return False
    
    return True
