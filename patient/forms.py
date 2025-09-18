from django import forms
from .models import Appointment, Prescription, Treatment, Doctor , Resource

# 📅 Appointment Booking Form
class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['doctor', 'appointment_date', 'appointment_time']
        widgets = {
            'appointment_date': forms.DateInput(attrs={'type': 'date'}),
            'appointment_time': forms.TimeInput(attrs={'type': 'time'}),
        }

    def __init__(self, *args, **kwargs):
        super(AppointmentForm, self).__init__(*args, **kwargs)
        self.fields['doctor'].queryset = Doctor.objects.all()
        self.fields['doctor'].label = "Select Doctor"

# 💊 Prescription Form
class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ['medication', 'instructions']
        widgets = {
            'medication': forms.Textarea(attrs={'rows': 3}),
            'instructions': forms.Textarea(attrs={'rows': 3}),
        }

# 🧪 Treatment Plan Form
class TreatmentForm(forms.ModelForm):
    class Meta:
        model = Treatment
        fields = ['diagnosis', 'plan', 'follow_up_required']
        widgets = {
            'diagnosis': forms.Textarea(attrs={'rows': 3}),
            'plan': forms.Textarea(attrs={'rows': 3}),
        }

class ResourceForm(forms.ModelForm):
    class Meta:
        model = Resource
        fields = ['name', 'department', 'quantity']
