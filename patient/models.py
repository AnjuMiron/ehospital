from django.db import models
from django.contrib.auth.models import User

# 🔐 Role-based profile
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=[
        ('Admin', 'Admin'),
        ('Doctor', 'Doctor'),
        ('Patient', 'Patient')
    ])

    def __str__(self):
        return f"{self.user.username} - {self.role}"

# 🏥 Department model
class Department(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name

# 👨‍⚕️ Doctor model
class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

# 👤 Patient model
class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    contact = models.CharField(max_length=15)
    address = models.TextField()
    email = models.EmailField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    blood_group = models.CharField(max_length=5, blank=True)
    medical_history = models.TextField(blank=True)
    allergies = models.TextField(blank=True)
    emergency_contact_name = models.CharField(max_length=100, blank=True)
    emergency_contact_number = models.CharField(max_length=15, blank=True)
    insurance_provider = models.CharField(max_length=100, blank=True)
    insurance_number = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.age})"

# 📅 Appointment model
class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, null=True, blank=True)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    status = models.CharField(max_length=20, choices=[
        ('Scheduled', 'Scheduled'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled')
    ], default='Scheduled')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-appointment_date', '-appointment_time']
        verbose_name_plural = "Appointments"

    def __str__(self):
        return f"{self.patient.name} with {self.doctor.user.get_full_name()} on {self.appointment_date}"

# 💊 Prescription model
class Prescription(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, null=True, blank=True)
    medication = models.TextField()
    instructions = models.TextField()
    date = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Prescriptions"

    def __str__(self):
        return f"Prescription for {self.patient.name} by {self.doctor.user.get_full_name()}"

# 🧪 Treatment model
class Treatment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    diagnosis = models.TextField()
    plan = models.TextField()
    date = models.DateField(auto_now_add=True)
    follow_up_required = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = "Treatments"

    def __str__(self):
        return f"Treatment for {self.patient.name} on {self.date}"

# 💳 Billing model
class Billing(models.Model):
    PAYMENT_CHOICES = [
        ('Cash', 'Cash'),
        ('Card', 'Card'),
        ('UPI', 'UPI'),
        ('Insurance', 'Insurance'),
    ]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)
    paid = models.BooleanField(default=False)
    payment_method = models.CharField(max_length=50, choices=PAYMENT_CHOICES, blank=True)
    transaction_id = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name_plural = "Bills"

    def __str__(self):
        return f"{self.patient.name} - ₹{self.amount} - {'Paid' if self.paid else 'Unpaid'}"

# 📚 Health education resources
class HealthResource(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    link = models.URLField(blank=True)
    category = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.title

# 🧯 Resource inventory
class Resource(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.quantity}) in {self.department.name}"
