
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def courses(request):
    return render(request, 'courses.html')

def facilities(request):
    return render(request, 'facilities.html')

def help_page(request):
    return render(request, 'help.html')

def contact(request):
    return render(request, 'contact.html')