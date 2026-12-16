from django.shortcuts import render, redirect
from.forms import StudentForm
def Insert_student(request):
    if request.method =='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirct('display')
        else:
            form=StudentForm()
        return render(request,'student_form.html', { 'form':form})

def Display(request):
    students=student.objects.all()
        return render(request,'display.html', { 'students':students})

def Update_student(request,id):
    Student=student.object.get(id=id)
    if request.method =='POST':
        form=StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirct('display')
        else:
            form=StudentForm(instance=student)
        return render(request,'student_form.html', { 'form':form})
def Delete_student(request,id):
    Student=student.object.get(id=id)
    if request.method =='POST':
        student.delete()
        return redirct('display')
    return render(request,'student_form.html', { 'form':form})


