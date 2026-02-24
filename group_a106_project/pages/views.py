from django.shortcuts import render
from django.http import HttpResponse
from datetime import date
from . models import Page

# Create your views here.

def index(request, pagename=''):
    pagename = '/' + pagename
    pg = Page.objects.get(permalink=pagename)
    context = {
    	'title': pg.title,
        'content': pg.bodytext,
        'page_list': Page.objects.all(),
    }
    return render(request, 'pages/page.html', context)
