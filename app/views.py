from django.shortcuts import render,get_object_or_404, redirect
from app.forms import StudentForm 
from django.contrib import messages
from app.models import Student

def welcome(request):
    return render(request, 'heropage.html')

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Student Registered Successfully")
            form=StudentForm()
            return redirect('std_list')
        else:
            messages.error(request, "Please Check your Error")

    else:

        form = StudentForm()
    return render(request,'add_std.html',{'form' : form})   


def student_list(request):
   students = Student.objects.all()
   return render(request, 'std_list.html',{'students': students})

 
# get single Students 

def get_student(request,id):
    students = get_object_or_404(Student, id=id)
    return render(request,'single_std.html',{'students':students})

def edit_student(request,id=id):
    students = get_object_or_404(Student, id = id)

    if request.method == "POST":
        form = StudentForm(request.POST,instance = students)
        
        if form.is_valid():
            form.save()
            messages.success(request,"Details Successfuly Edited")
            return redirect('get_student', id = students.id)
        else:
            messages.error(request, "Please edit details in Proper way")
    else :
        form = StudentForm(instance=students)
    return render(request,"edit_std.html", {'students':students, 'form' : form})


def delete_student(request, id):
    students = get_object_or_404(Student, id = id )

    if request.method == 'POST':
        students.delete()
        messages.success(request, 'Details Deleted Successfully')
        return redirect('std_list')
    else :
        messages.error(request, 'Something Went Wrong')

    return render(request, 'delete.html', {'students':students})


from app.models import User
from app.forms import userForm,profileForm

def create_user_profile(request):
    if request.method == 'POST':
        user_form = userForm(request.POST)
        profile_form = profileForm(request.POST)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            profile = profile_form.save(commit = False)

            profile.user = user
            profile.save()
            return redirect('p-v', id = user.id)

           
    else :
        user_form = userForm()
        profile_form = profileForm()
    return render(request, 'create_prfile.html',{'user_form':user_form,'profile_form':profile_form})



def profile_view(request,id):
    user = get_object_or_404(User,id=id)
    profile =user.profile

    return render(request, "profile.html",{'user':user, 'profile':profile})




from django.http import HttpResponse

def test_function(request):
    return HttpResponse("hello Function")


from django.views import View

class test_class(View):
    def get(self,request):
        return HttpResponse("hello class based views")
    
    
def test_hello(request):
    return render(request,"test.html")