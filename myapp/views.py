from django.shortcuts import render
from django.shortcuts import render
from django.http import HttpResponse
from .models import person
from .models import employee
from .forms import userforms
from.forms import employeeform
from myapp .forms import studentform
from myapp .functions import handle_uplode_file
def home(request):
    s1="<h1>welcome to my home page</h1>"
    "<title>home page</title>"
    return HttpResponse(s1)

def couselist(request):
    s1="<h1><ol><li>c++,python,html,java,c sharp</li></ol></h1>"
    return HttpResponse(s1)


def hellotemplate(request):
    data={
        'title':'this is my first templet page',
        'bdata':'welocme to my templet home page',
    }
    return render(request,'test.html',data)

def displaydata(request):
    data={
        'bdata':'welcome to list of cities',
        'cities':['pune','mumbai','delhi','nasik'],
    }
    return render (request,'test2.html',data)

def displaystudent(request):
    data={
        'student_detials':[
            {'Rollno':'1','Name':'Adesh','Marks':'86'},
            {'Rollno':'2','Name':'Piyush','Marks':'98'},
            {'Rollno':'3','Name':'Harshal','Marks':'97'},
            {'Rollno':'4','Name':'Omkar','Marks':'95.45'},
        ],
    }
    return render(request,"student.html",data)

def displayperson(request):
    persondata=person.objects.all()
    data={'persondata':persondata}
    return render(request,"persondata.html",data)

def displayemployee(request):
    employeedata=employee.objects.all()
    data={'employeedata':employeedata}
    return render(request,"employeedata.html",data)

def userdata(request):
    data={}
    uform=userforms()
    data={
        'form':uform,
    }
    return render(request,'userdata.html',data)

def displaystudentform(request):
    if request.method=='POST':
        student=studentform(request.POST,request.FILES)
        if student.is_valid():
            handle_uplode_file(request.FILES['file'])
            return HttpResponse("<h3>file upoded sucessfulluy")
        
    else:
        student=studentform()
        return render(request,"student1.html",{'form':student})
    
    
def employee_form_view(request):
    if request.method=='POST':
        form=employeeform(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
    else:
        form=employeeform()
        return render(request,'employee.html',{'form':form})