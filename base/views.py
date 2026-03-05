from django.shortcuts import render, redirect, get_object_or_404
from .forms import DoctorForm, PatientForm, AppointmentForm
from .models import Doctor, Patient, Appointment

def home(request):

    doctor_count = Doctor.objects.count()
    patient_count = Patient.objects.count()
    appointment_count = Appointment.objects.count()

    context = {
        'doctors': doctor_count,
        'patients': patient_count,
        'appointments': appointment_count
    }

    return render(request, 'home.html', context)

# Read (List Doctors)
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {'doctors': doctors})

#create
def add_doctor(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('doctor_list')
    return render(request, 'add_doctor.html', {'form': form})

# Update Doctor
def update_doctor(request, pk):
    doctor = get_object_or_404(Doctor, id=pk)

    form = DoctorForm(request.POST or None, instance=doctor)

    if form.is_valid():
        form.save()
        return redirect('doctor_list')

    return render(request, 'add_doctor.html', {'form': form})


# Delete Doctor
def delete_doctor(request, pk):

    doctor = Doctor.objects.get(id=pk)

    if request.method == "POST":
        doctor.delete()
        return redirect('doctor_list')

    return render(request, "confirm_delete.html")


#read patient
def patient_list(request):
    patients = Patient.objects.all()
    search = request.GET.get('search')
    if search:
        patients = patients.filter(name__icontains=search)
    return render(request, 'patient_list.html', {'patients': patients})

#create patient 
def add_patient(request):
    form = PatientForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('patient_list')
    return render(request, 'add_patient.html', {'form': form})

#update patient
def update_patient(request, pk):
    patient = get_object_or_404(Patient, id=pk)
    form = PatientForm(request.POST or None, instance=patient)

    if form.is_valid():
        form.save()
        return redirect('patient_list')

    return render(request, 'add_patient.html', {'form': form})


# Delete Patient
def delete_patient(request, pk):

    patient = Patient.objects.get(id=pk)

    if request.method == "POST":
        patient.delete()
        return redirect('patient_list')

    return render(request, "confirm_delete.html")
#appointment
# Read (List Appointments)
def appointment_list(request):

    appointments = Appointment.objects.all()

    return render(request, "appointment_list.html", {"appointments": appointments})


# Create Appointment
def add_appointment(request):

    form = AppointmentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect("appointment_list")

    return render(request, "add_appointment.html", {"form": form})


# Update Appointment
def update_appointment(request, pk):

    appointment = get_object_or_404(Appointment, id=pk)

    form = AppointmentForm(request.POST or None, instance=appointment)

    if form.is_valid():
        form.save()
        return redirect("appointment_list")

    return render(request, "add_appointment.html", {"form": form})

#delete
def delete_appointment(request, pk):

    appointment = Appointment.objects.get(id=pk)

    if request.method == "POST":
        appointment.delete()
        return redirect('appointment_list')

    return render(request, "confirm_delete.html")