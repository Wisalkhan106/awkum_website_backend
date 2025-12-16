from django.contrib import admin

# Register your models here.
from .models import Department, Program , Faculty , Chancler , ViceChancler

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'department', 'duration' , 'image')
    list_filter = ('department',)
    search_fields = ('title',)

@admin.register(Faculty)
class FacultyAdming(admin.ModelAdmin):
    list_display = ("id" , 'department' , 'name' ,'designation' , 'email' , 'image')

@admin.register(Chancler)
class ChanclerAdming(admin.ModelAdmin):
    list_display = ("id" ,  'name' ,'designation' , 'massege' , 'email' , 'image')

@admin.register(ViceChancler)
class VchanclerAdming(admin.ModelAdmin):
    list_display = ("id" ,  'name' ,'designation' , 'massege' , 'email' , 'image')
