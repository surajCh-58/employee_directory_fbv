from django.shortcuts import *
from . models import *
from . forms import *

def InsertEdit(request,pk=None):
    instance=get_object_or_404(employee_db,id=pk) if pk else None
    if request.method=="POST":
        form=EmployeeForm(request.POST,instance=instance)
        if form.is_valid():
            form.save()
            return redirect("allemployee")
    else:
        form=EmployeeForm(instance=instance)
        return render(request,"insertedit.html",{'form':form})
def AllEmployee(request):
    employee=employee_db.objects.all()
    query=request.GET.get('q')
    if query:
        employee=employee.filter(name__icontains=query)
    return render(request,"allemployee.html",{'employee':employee})
def DeleteEmployee(request,pk):
    employee=get_object_or_404(employee_db,id=pk)
    if request.method=="POST":
        employee.delete()
        return redirect("allemployee")
    else:
        return render(request,"confirmdelete.html",{'employee':employee})