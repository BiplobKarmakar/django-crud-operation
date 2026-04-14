"""
URL configuration for university project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from versity.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('students/',students, name='students'),
    path('addStudent/',addStudent, name='addStudent'),
    path('updateStudent/<str:myid>',updateStudent, name='updateStudent'),
    path('deleteStudent/<str:myid>',deleteStudent, name='deleteStudent'),
    path('viewStudent/<str:myid>',viewStudent, name='viewStudent'),
     # teachers
    path('teachers/',teachers, name='teachers'),
    path('addTeacher/',addTeacher, name='addTeacher'),
    path('updateTeacher/<str:myid>',updateTeacher, name='updateTeacher'),
    path('deleteTeacher/<str:myid>',deleteTeacher, name='deleteTeacher'),
    path('viewTeacher/<str:myid>',viewTeacher, name='viewTeacher'),
    path('allViews/',allViews, name='allViews'),

    

]
