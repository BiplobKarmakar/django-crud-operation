from django.shortcuts import render,redirect
from .models import StudentInfo,TeacherInfo, ManagementInfo

# Create your views here.
def students(request):
    studentrecords=StudentInfo.objects.all();
    studentDict={
        'students':studentrecords
    }
    return render(request, 'students.html',studentDict)

def addStudent(request):
    if request.method=='POST':
        fname=request.POST.get('firstname')
        lname=request.POST.get('lastname')
        dept=request.POST.get('department')
        dist=request.POST.get('district')

        student=StudentInfo(firstname=fname, lastname=lname, dept=dept,district=dist)
        student.save()
        return redirect('students')

    return render(request, 'addStudent.html')

def updateStudent(request, myid):
    student=StudentInfo.objects.get(id=myid)
    

    if request.method=='POST':
        student.firstname=request.POST.get('firstname')
        student.lastname=request.POST.get('lastname')
        student.dept=request.POST.get('dept')
        student.district=request.POST.get('district')

        student.save()

        return redirect('students')
    studentDict={
        "student":student
    }
    
    return render(request,'updateStudent.html',studentDict)

def deleteStudent(request,myid):
    student=StudentInfo.objects.get(id=myid)

    student.delete()

    return redirect('students') 
def viewStudent(request,myid):
    student=StudentInfo.objects.get(id=myid)

    studentDict={
        'student':student
    } 

    return render(request,'viewStudent.html',studentDict)    

# Teacher 

def teachers(request):
    teachers=TeacherInfo.objects.all()
    teacherDict={
        'teachers':teachers
    }

    return render(request,'teachers.html',teacherDict)

def addTeacher(request):
    if request.method=='POST':
        name=request.POST.get('name')
        dept=request.POST.get('dept')
        age=request.POST.get('age')
        designation=request.POST.get('designation')

        teacher=TeacherInfo(name=name,dept=dept,age=age,designation=designation)
        teacher.save()

        return redirect('teachers')
    return render(request, 'addTeacher.html')     

def updateTeacher(request, myid):

    teacher=TeacherInfo.objects.get(id=myid)
    if request.method=='POST':
        teacher.name=request.POST.get('name')
        teacher.dept=request.POST.get('dept')
        teacher.age=request.POST.get('age')
        teacher.designation=request.POST.get('designation')

        teacher.save()

        return redirect('teachers')
    teacherDict={
        'teacher':teacher
       
   } 
    return render(request,'updateTeacher.html', teacherDict)

def deleteTeacher (request,myid):
    teacher=TeacherInfo.objects.get(id=myid)
    teacher.delete()

    return redirect('teachers')

def viewTeacher(request, myid):
    teacher=TeacherInfo.objects.get(id=myid)

    teacherDict={
        'teacher':teacher
    }

    return render(request,'viewTeacher.html',teacherDict)
def allViews(request):
    teachers=TeacherInfo.objects.all()
    students=StudentInfo.objects.all()
    managements=ManagementInfo.objects.all()
    

    allDataDict={
        'teachers':teachers,
        'students':students,
        'managements':managements
    }
    return render(request,'allViews.html',allDataDict)

