from django.shortcuts import render,redirect
from django.views import View

from employees.forms import EmployeesForm
from .models import Employee

# Create your views here.
class Home(View):
    def get(self, request):
        return render(request,'home.html')

class AddEmployee(View):
    def get(self, request):
        form_instance=EmployeesForm()
        context = {'form':form_instance}
        return render(request,'addemployee.html',context)
    def post(self,request):
        form_instance=EmployeesForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect ('employees:employeelist')

class Employeelist(View):
    def get(self, request):
        b=Employee.objects.all()
        context={'employee':b}
        return render(request,'employeelist.html',context)

class Detail(View):
    def get(self, request,i):
        b=Employee.objects.get(id=i)
        context={'employee':b}
        return render(request,'detail.html',context)
class Update(View):
    def post(self,request,i):
        b=Employee.objects.get(id=i)
        form_instance = EmployeesForm(request.POST, request.FILES,instance=b)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('employees:employeelist')
    def get(self,request,i):
        b=Employee.objects.get(id=i)
        form_instance=EmployeesForm(instance=b)
        context={'form':form_instance}
        return render(request,'update.html',context)
class Delete(View):
    def get(self,request,i):
        b=Employee.objects.get(id=i)
        b.delete()
        return redirect('employees:employeelist')