from django import forms

from app.models import Student

class StudentForm(forms.ModelForm):
    class Meta:

        model = Student
        fields = ['name','age','course','Email']

from app.models import User,Profile
class userForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['id','name','location']

class profileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["age","date_of_birth","bio"]
