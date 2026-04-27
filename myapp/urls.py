from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('courses/', views.couselist),
    path('hellotemplate/',views.hellotemplate,name='hellotemplate'),
    path('displaydata/',views.displaydata,name='diaplaydata'),
    path('displaystudent/',views.displaystudent,name='displaystudent'),
    path('displayperson/',views.displayperson,name='displayperson'),
    path('displayemployee/',views.displayemployee,name='displayemployee'),
    path('displayuser/',views.userdata),
    path('displaystudentform/',views.displaystudentform),
    path('displayemployeeform/',views.employee_form_view,name='displayemployeeform'),
]
