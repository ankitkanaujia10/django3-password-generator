from django.shortcuts import render
from django.http import HttpResponse
import random

def home(request):
    return render(request, 'generator/home.html')

def about(request):
    return render(request, 'generator/about.html')

def password(request):

    thepassword = ''

    characters = list('abcdefghijklmnopqrstuvwxyz')
    
    length = int(request.GET.get('length',12))

    if request.GET.get('Uppercase'):
        characters.extend(list('ABCDEFGHIJKLMNOPQRSTUVWXYZ'))

    if request.GET.get('numbers'):
        characters.extend(list('1234567890'))

    if request.GET.get('special'):
        characters.extend(list('!@#$%^&*()_+=-'))

    for i in range(length):
        thepassword = thepassword + random.choice(characters)

    return render(request, 'generator/password.html', {'password':thepassword})

# Create your views here
