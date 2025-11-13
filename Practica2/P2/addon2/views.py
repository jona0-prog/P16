from django.shortcuts import render

def home(request):
    return render(request, "addon2/home.html")