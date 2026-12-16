from django.urls import path
from.import views
urlspatterns=[
    path('insert/',views.insert_student, name='insert'),
    path('display/',views.display, name='display'),
    path('update/<int:id>/',views.update_student, name='update'),
    path('delete/<int:id>',views.delete_student, name='delete'),
]