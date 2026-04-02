from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse('Home')

def contato(request):
    return HttpResponse('Nosso contato')

def sobre(request):
    return HttpResponse('Sobre nós')
