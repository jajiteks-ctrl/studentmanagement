from django.contrib import admin
from app.models import Student,Profile,User


# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'age', 'Email', 'course']

admin.site.register(Student,StudentAdmin)
admin.site.register(User)
admin.site.register(Profile)