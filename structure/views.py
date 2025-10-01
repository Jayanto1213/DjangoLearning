from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to the structure Home Page!")

def about(request):
    return HttpResponse("About the structure")

from django.shortcuts import render

def home(request):
    return render(request, 'structure/home.html')  # specify the path relative to templates folder

