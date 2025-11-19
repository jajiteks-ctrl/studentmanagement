"""
URL configuration for project project.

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
from app.views import add_student,student_list,get_student,edit_student, delete_student,welcome,create_user_profile,profile_view,test_function,test_hello


urlpatterns = [
    path('admin/', admin.site.urls),
    path("",welcome),
    path("add_student",add_student, name = "add_student"),
    path('std_list',student_list, name = "std_list"),
    path('get_student/<int:id>', get_student,name = "get_student"),
    path('edit_student/<int:id>',edit_student, name = 'edit_student'),
    path('delete_student/<int:id>/', delete_student,name = 'delete'),
    
    path("test",test_hello),

    path("create-profile",create_user_profile, name = 'c-p'),
    path('profile_view/<int:id>',profile_view,name = 'p-v'),
    path("test_func",test_function),
    # path("test_class", test_class.as_view())


]
