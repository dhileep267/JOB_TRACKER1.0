from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return HttpResponse("Welcome to Job Tracker")

def register(request):
    if request.method == "POST":
        email = request.POST.get('email')
        return HttpResponse(f"Registered: {email}")

    return HttpResponse("Registration page")


def students(request):
    if request.method == "POST":
        email = request.POST.get('email')
        return HttpResponse(f"Registered: {email}")

    return HttpResponse("Registration page")
def description(request):
    if request.method == "POST":
        email=request.POST.get('email')
        return HttpResponse("this is review page")