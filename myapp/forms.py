from django import forms
class userforms(forms.Form):
    first_name=forms.CharField(label="enter first name",max_length=70)
    last_name=forms.CharField(label="enter last name",max_length=70)
    rollno=forms.IntegerField(label="enter rollno")
    address=forms.CharField(label="enter address",max_length=160)
    
class studentform(forms.Form):
    first_name=forms.CharField(label="first name")
    last_name=forms.CharField(label="last name")
    emai=forms.CharField(label="enter email")
    file=forms.FileField()
    
class employeeform(forms.Form):
    employee_name=forms.CharField(label="enter employee name",max_length=70)
    last_name=forms.CharField(label="enter your last name",max_length=70)
    employeeid=forms.IntegerField(label='enter employeeid')
    salary=forms.IntegerField(label="enter salary")