from django.contrib import admin
from myapp.models import student
from myapp.models import person
from myapp.models import employee

class student_admin(admin.ModelAdmin):
    list_display=['first_name','last_name','email']

admin.site.register(student,student_admin)

class p_admin(admin.ModelAdmin):
    list_display=['id','pname','address','age']
    
admin.site.register(person,p_admin)

class employee_admin(admin.ModelAdmin):
    list_display=['empid','ename','esalary']
    
admin.site.register(employee,employee_admin)