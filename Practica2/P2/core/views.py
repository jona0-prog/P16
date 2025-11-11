from django.shortcuts import render

# Create your views here.
from django.shortcuts render

def index(request):
    return render(request, "core/index.html")
    