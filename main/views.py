from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import *


@login_required
def list_doctor(request):
    departs = Department.objects.all()
    doctors = Doctor.objects.all()
    q = request.GET.get('q', '').strip()
    if q:
        doctors = doctors.filter(full_name__icontains=q)

    depart = request.GET.get('department_id', '')
    if depart.isdigit():
        depart = int(depart)
        doctors = doctors.filter(department__id = depart)

    order = request.GET.get('order')
    if order=='experiance':
        doctors = doctors.order_by('-experiance')

    return render(request, 'list.html', {'doctors': doctors, 'departs': departs, 'selected_depart': depart})


@login_required
def create_doctor(request):
    departs = Department.objects.all()
    if request.method == 'POST':
        Doctor.objects.create(
            full_name = request.POST.get('full_name'),
            specializa = request.POST.get('specializa'),
            experiance = request.POST.get('experiance'),
            department_id = request.POST.get('department_id'),
            photo = request.FILES.get('photo'),
        )
        return redirect('list_doctor')

    return render(request, 'form.html', {'title': 'Create Doctor', 'departs': departs})


@login_required
def update_doctor(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    departs = Department.objects.all()
    if request.method == 'POST':

        doctor.full_name = request.POST.get('full_name')
        doctor.specializa = request.POST.get('specializa')
        doctor.experiance = request.POST.get('experiance')
        doctor.department_id = request.POST.get('department_id')
        if request.FILES.get('photo'):
            doctor.photo = request.FILES.get('photo')
        doctor.save()
        return redirect('list_doctor')

    return render(request, 'form.html', {'title': 'Update Doctor',
                                         'departs': departs, 'doctor': doctor})

@login_required
def delete_doctor(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        doctor.delete()
        return redirect('list_doctor')
    return render(request, 'delete-doctor.html', {'doctor': doctor})



@login_required
def list_depart(request):
    departs = Department.objects.all()
    return render(request, 'depart.html', {'departs': departs})


@login_required
def create_depart(request):
    if request.method == 'POST':
        Department.objects.create(
            name = request.POST.get('name'),
        )
        return redirect('list_depart')

    return render(request, 'form-depart.html')


@login_required
def delete_depart(request, pk):
    depart = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        depart.delete()
        return redirect('list_depart')
    return render(request, 'delete.html', {'depart': depart})

@login_required
def detail_depart(request, pk):
    depart = get_object_or_404(Department, pk=pk)
    depart_doctors = depart.doctors.all()

    return render(request, 'detail-depart.html', {'depart': depart, 'depart_doctors': depart_doctors})



@login_required
def list_apoint(request):
    apoints = Appointment.objects.filter(user=request.user)
    return render(request, 'apoints.html', {'apoints': apoints})


@login_required
def create_apoint(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        Appointment.objects.create(doctor = doctor,user = request.user,appoint_date = request.POST.get('appoint_date'),)
        return redirect('list_apoint')

    return render(request, 'form-apoints.html', {'doctor': doctor})


@login_required
def cancel_apoint(request, pk):
    apoint = get_object_or_404(Appointment, pk=pk, user=request.user)
    if request.method == 'POST':
        apoint.status = 'cancelled'
        apoint.save()
    return redirect('list_apoint')
