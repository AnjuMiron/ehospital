from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import HealthResource
from .models import (
    Patient, Appointment, Billing, HealthResource,
    Prescription, Treatment, Doctor, Resource, Department, Profile
)
from .forms import AppointmentForm, PrescriptionForm, TreatmentForm, ResourceForm

# -------------------- AUTH VIEWS --------------------

def smart_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if not hasattr(user, 'profile'):
                messages.error(request, "No role assigned. Please contact admin.")
                return redirect('login')
            messages.success(request, f"Welcome {user.username}!")
            return redirect('role_redirect')
        else:
            messages.error(request, "Invalid credentials.")
    return render(request, 'login.html')

@login_required
def role_redirect(request):
    role = request.user.profile.role
    if role == 'Patient':
        return redirect('patient_dashboard')
    elif role == 'Doctor':
        return redirect('doctor_dashboard')
    elif role == 'Admin':
        return redirect('admin_dashboard')
    else:
        return redirect('login')

# -------------------- PATIENT VIEWS --------------------

@login_required
def patient_dashboard(request):
    patient = get_object_or_404(Patient, user=request.user)
    context = {
        'appointments': Appointment.objects.filter(patient=patient),
        'prescriptions': Prescription.objects.filter(patient=patient),
        'treatments': Treatment.objects.filter(patient=patient),
        'bills': Billing.objects.filter(patient=patient),
        'resources': Resource.objects.select_related('department').all(),  # 👈 Add this
        'patient': patient,
    }
    return render(request, 'patient/dashboard.html', context)

@login_required
def book_appointment(request):
    patient = get_object_or_404(Patient, user=request.user)
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.save()
            messages.success(request, "Appointment booked successfully.")
            return redirect('patient_dashboard')
    else:
        form = AppointmentForm()
    return render(request, 'patient/book_appointment.html', {'form': form})

@login_required
def billing_overview(request):
    patient = get_object_or_404(Patient, user=request.user)
    bills = Billing.objects.filter(patient=patient)
    return render(request, 'patient/billing.html', {'bills': bills})

@login_required
def health_resources(request):
    resources = Resource.objects.select_related('department').all()
    return render(request, 'patient/health_resources.html', {'resources': resources})

# -------------------- DOCTOR VIEWS --------------------

@login_required
def doctor_dashboard(request):
    doctor = get_object_or_404(Doctor, user=request.user)
    appointments = Appointment.objects.filter(doctor=doctor)
    return render(request, 'doctor/dashboard.html', {'appointments': appointments})

@login_required
def view_patient(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    prescriptions = Prescription.objects.filter(patient=patient)
    treatments = Treatment.objects.filter(patient=patient)
    return render(request, 'doctor/view_patient.html', {
        'patient': patient,
        'prescriptions': prescriptions,
        'treatments': treatments
    })

@login_required
def add_prescription(request, patient_id):
    doctor = get_object_or_404(Doctor, user=request.user)
    patient = get_object_or_404(Patient, id=patient_id)
    if request.method == 'POST':
        form = PrescriptionForm(request.POST)
        if form.is_valid():
            prescription = form.save(commit=False)
            prescription.doctor = doctor
            prescription.patient = patient
            prescription.save()
            messages.success(request, "Prescription added.")
            return redirect('view_patient', patient_id=patient.id)
    else:
        form = PrescriptionForm()
    return render(request, 'doctor/add_prescription.html', {'form': form, 'patient': patient})

@login_required
def add_treatment(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    if request.method == 'POST':
        form = TreatmentForm(request.POST)
        if form.is_valid():
            treatment = form.save(commit=False)
            treatment.patient = patient
            treatment.save()
            messages.success(request, "Treatment added.")
            return redirect('view_patient', patient_id=patient.id)
    else:
        form = TreatmentForm()
    return render(request, 'doctor/add_treatment.html', {'form': form, 'patient': patient})

# -------------------- ADMIN VIEWS --------------------

def is_admin(user):
    return hasattr(user, 'profile') and user.profile.role == 'Admin'

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    context = {
        'total_patients': Patient.objects.count(),
        'total_doctors': Doctor.objects.count(),
        'total_appointments': Appointment.objects.count(),
        'total_bills': Billing.objects.count(),
        'unpaid_bills': Billing.objects.filter(paid=False).count(),
    }
    return render(request, 'admin/dashboard.html', context)

@login_required
@user_passes_test(is_admin)
def view_patients(request):
    patients = Patient.objects.all()
    return render(request, 'admin/view_patients.html', {'patients': patients})

@login_required
@user_passes_test(is_admin)
def view_doctors(request):
    doctors = Doctor.objects.all()
    return render(request, 'admin/view_doctors.html', {'doctors': doctors})

@login_required
@user_passes_test(is_admin)
def resource_inventory(request):
    resources = Resource.objects.select_related('department').all()
    return render(request, 'admin/resource_inventory.html', {'resources': resources})


def patient_register(request):
    return render(request, 'register.html')  # or whatever template you use

@login_required
@user_passes_test(is_admin)
def insurance_resources(request):
    resources = HealthResource.objects.all()
    return render(request, 'admin/health_resources.html', {'resources': resources})


@login_required
@user_passes_test(is_admin)
def add_resource(request):
    if request.method == 'POST':
        form = ResourceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Resource added successfully.")
            return redirect('resource_inventory')
    else:
        form = ResourceForm()
    return render(request, 'admin/add_resource.html', {'form': form})


