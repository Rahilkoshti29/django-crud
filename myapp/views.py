from django.shortcuts import render, redirect, get_object_or_404
from . forms import StudentForm
from .models import Student
from django.http import HttpResponse
# Create your views here.
def display(request):
    students = Student.objects.all()
    return render(request, 'display.html', {'students': students})

def add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('display')  
    else:
        form = StudentForm()
    return render(request, 'add.html', {'form': form})

def update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('display')
    else:
        form = StudentForm(instance=student)
    return render(request, 'update_student.html', {'form': form})


def delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
        return redirect('display')
    return render(request, 'delete_student.html', {'student': student})