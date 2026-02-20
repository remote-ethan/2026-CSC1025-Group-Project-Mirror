from django.shortcuts import render
from django.http import HttpResponse
from datetime import date
from . models import Page

# Create your views here.

def index(request):
  pg = Page.objects.get(permalink='/')
  return HttpResponse(pg.bodytext)