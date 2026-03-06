from django.shortcuts import render
# Create your views here.
from django.http import HttpResponse

def index(request):
	return  HttpResponse("Hellboy, Abhinav. You are  at the polls index, Hello")

