from django.urls import path
from . import views

urlpatterns = [
    # -------------------- Auth --------------------
    path('register/', views.patient_register, name='patient_register'),
    path('login/', views.smart_login, name='login'),
    path('redirect/', views.role_redirect, name='role_redirect'),

    # -------------------- Patient --------------------
    path('dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('book/', views.book_appointment, name='book_appointment'),
    path('billing/', views.billing_overview, name='billing_overview'),
    path('resources/', views.health_resources, name='health_resources'),

    # -------------------- Doctor --------------------
    path('doctor/dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('doctor/patient/<int:patient_id>/', views.view_patient, name='view_patient'),
    path('doctor/prescribe/<int:patient_id>/', views.add_prescription, name='add_prescription'),
    path('doctor/treat/<int:patient_id>/', views.add_treatment, name='add_treatment'),

    # -------------------- Admin --------------------
    path('panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('panel/patients/', views.view_patients, name='view_patients'),
    path('panel/doctors/', views.view_doctors, name='view_doctors'),
    path('panel/resources/', views.resource_inventory, name='resource_inventory'),
    path('panel/add-resource/', views.add_resource, name='add_resource'),
    path('panel/insurance/', views.health_resources, name='health_resources'),  # ✅ New line
]
