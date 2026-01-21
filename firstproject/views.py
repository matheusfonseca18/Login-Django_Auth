from django.shortcuts import render
from django.http import HttpResponse

def home_view(request):
    return render(request, 'home.html')

def sign_up_view(request):
    return render(request, 'signup.html')

def login_view(request):
    return render(request, 'login.html')