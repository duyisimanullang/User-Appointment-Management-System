from django import forms
from .models import Appointment
from django.contrib.auth import get_user_model
import pytz

class AppointmentForm(forms.ModelForm):
    start_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))
    start_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time', 'min': '08:00', 'max': '17:00', 'class': 'form-control'}))
    end_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))
    end_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time', 'min': '08:00', 'max': '17:00', 'class': 'form-control'}))
    participants = forms.ModelMultipleChoiceField(
        queryset=get_user_model().objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Appointment
        fields = ['title', 'description', 'participants']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        if self.instance and self.instance.pk and self.instance.start and self.instance.end:
            # For edit, populate date and time
            self.fields['start_date'].initial = self.instance.start.date()
            self.fields['start_time'].initial = self.instance.start.time()
            self.fields['end_date'].initial = self.instance.end.date()
            self.fields['end_time'].initial = self.instance.end.time()

    def clean_start_time(self):
        start_time = self.cleaned_data.get('start_time')
        if start_time:
            if start_time < forms.TimeField().to_python('08:00') or start_time > forms.TimeField().to_python('17:00'):
                raise forms.ValidationError("Start time must be between 08:00 and 17:00.")
        return start_time

    def clean_end_time(self):
        end_time = self.cleaned_data.get('end_time')
        if end_time:
            if end_time < forms.TimeField().to_python('08:00') or end_time > forms.TimeField().to_python('17:00'):
                raise forms.ValidationError("End time must be between 08:00 and 17:00.")
        return end_time

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        start_time = cleaned_data.get('start_time')
        end_date = cleaned_data.get('end_date')
        end_time = cleaned_data.get('end_time')

        if start_date and start_time and end_date and end_time:
            from django.utils import timezone
            import pytz
            # Combine date and time into datetime (assume UTC)
            start_datetime = timezone.datetime.combine(start_date, start_time, tzinfo=pytz.UTC)
            end_datetime = timezone.datetime.combine(end_date, end_time, tzinfo=pytz.UTC)

            if start_datetime >= end_datetime:
                raise forms.ValidationError("End time must be after start time.")

            # Set the combined datetimes for the model
            cleaned_data['start'] = start_datetime
            cleaned_data['end'] = end_datetime

        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        # The clean method has already set start and end
        if commit:
            instance.save()
            self.save_m2m()
        return instance
