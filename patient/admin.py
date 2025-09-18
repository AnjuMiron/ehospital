from django.contrib import admin
from .models import Patient, Doctor, Profile, Department, Appointment, Prescription, Treatment, Billing, HealthResource, Resource

admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Profile)
admin.site.register(Department)
admin.site.register(Appointment)
admin.site.register(Prescription)
admin.site.register(Treatment)
admin.site.register(Billing)
admin.site.register(HealthResource)
admin.site.register(Resource)
