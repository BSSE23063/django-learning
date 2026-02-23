from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse


students = [
    {   
        'name':'Umair',
        'age': 20,
        'course': 'Python'
    },
    {
        'name':'Ali',
        'age': 22,

        'course': 'Django'
    },
    {
        'name':'Ahmed',
        'age': 21,
        'course': 'JavaScript'
    }
]

def home(request):
    return render(request,'index.html', {'students':students})
