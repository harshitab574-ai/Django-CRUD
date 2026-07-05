from django.shortcuts import render,redirect
from .forms import StudentForm
from .models import Student


# Create your views here.
def home(request):
    return render(request,'home.html')


def contact(request):
    return render(request, 'contact.html')


def about(request):
    return render(request,'about.html')


def navbar(request):
    return render(request,'navbar.html')


def base(request):
    return render(request,'base.html')


def student_form(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form=StudentForm()
        
    return render(request,'student_form.html',{'form' :form})



def student_list(request):
    students=Student.objects.all()
    return render(request,'student_list.html',{'students':students})


def update_student(request,id):
    student=Student.objects.get(id=id)

    if request.method=="POST":
        form=StudentForm(request.POST,instance=student)

        if form.is_valid():
            form.save()

    else:
        form=StudentForm(instance=student)

    return render(request,"student_form.html" ,{"form":form})

def delete_student(request,id):
    student=Student.objects.get(id=id)

    student.delete()

    return redirect('student_list')