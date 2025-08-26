
from django.shortcuts import render
from .models import Student

def home(request):
    students = Student.objects.all()   # نجيب كل الطلاب من الداتابيز
    return render(request, 'home.html', {'students': students})
