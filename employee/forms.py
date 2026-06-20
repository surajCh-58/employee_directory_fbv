from django import forms
from . models import *
class EmployeeForm(forms.ModelForm):
    class Meta:
        model=employee_db
        fields=['name','department','salary']
        labels={
            'name':'Enter Name:',
            'department':'Enter Department',
            'salary':'Enter Salary'
        }
        widgets={
            'name':forms.TextInput(attrs={'placeholder':'Enter your name'}),
            'department':forms.TextInput(attrs={'placeholder':'Enter your department'}),
            'salary':forms.TextInput(attrs={'placeholder':'Enter your salary'})
        }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        common_class="form-control"
        for field in self.fields.values():
            field.widget.attrs.update({'class':common_class})