from django.shortcuts import render
from django.http import HttpResponse

from .models import Tour

# Create your views here.

def home(request):
    tours = Tour.objects.all()
    return render(request, 'home.html', {'tours': tours})
