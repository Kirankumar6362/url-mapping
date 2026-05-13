from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse('<h1>csk captain is ruturaj gaikwad</h1>')
def vicecaptain(request):
    return HttpResponse('<h1>csk vicecaptain is sanju samson</h1>')