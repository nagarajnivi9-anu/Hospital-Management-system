from django.urls import path
from . import views

urlpatterns = [

    # Home Dashboard
    path('', views.home, name='home'),

    # Doctor CRUD
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctors/add/', views.add_doctor, name='add_doctor'),
    path('doctors/update/<int:pk>/', views.update_doctor, name='update_doctor'),
    path('doctors/delete/<int:pk>/', views.delete_doctor, name='delete_doctor'),

    # Patient CRUD
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/add/', views.add_patient, name='add_patient'),
    path('patients/update/<int:pk>/', views.update_patient, name='update_patient'),
    path('patients/delete/<int:pk>/', views.delete_patient, name='delete_patient'),

    # Appointment CRUD
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('appointments/add/', views.add_appointment, name='add_appointment'),
    path('appointments/update/<int:pk>/', views.update_appointment, name='update_appointment'),
    path('appointments/delete/<int:pk>/', views.delete_appointment, name='delete_appointment'),

]