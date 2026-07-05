from django.contrib import admin
from .models import Student
# Register your models here.

@admin .register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display=['id','name','email','age','phone']
    search_fields=['name','email']
    list_filter=['age']
    list_per_page=10