from django import forms
from.models import Student
class StudentForm(forms.ModelForm):
    class Meta:
        Model=Student
        fields=['name','age','course']