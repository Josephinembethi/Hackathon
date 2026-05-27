from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
# Create your views here.
def home(request):
    return HttpResponse("Welcome to my first Django project!")
def hello_world(request):
    return HttpResponse("Hello World!")

class HelloEthiopia(View):
    def get(self,request):
        return HttpResponse("Hello Ethiopia")