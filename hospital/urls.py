from django.contrib import admin
from django.urls import path
from django.shortcuts import redirect
from myhospital import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('student/', views.student_form, name='student_form'),
    path('', lambda request: redirect('student_form')),
]