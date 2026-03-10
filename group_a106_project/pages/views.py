from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.core.mail import send_mail, get_connection
import random
from .models import Page, Price, Reference, Author
from .forms import InformationRequestForm


def index(request, pagename="home"):
    permalink = f"/{pagename}/"
    pg = get_object_or_404(Page, permalink=permalink)
    context = {
        "title": pg.title,
        "content": pg.bodytext,
        "page_list": Page.objects.all(),
        "references": pg.references.all(),  # being ordered in models
        "page_authors": pg.authors.order_by('last_name'),
    }
    return render(request, "pages/page.html", context)

def about(request):
    context = {
        'title': 'About',
        'authors': Author.objects.order_by('last_name'),
        'page_list': Page.objects.all(),
				"references": Reference.objects.filter(order__in=[21]),
    }
    return render(request, 'pages/about.html', context)

def prices(request):
    context = {
        "title": "Prices",
        "prices": Price.objects.all(),
        "page_list": Page.objects.all(),  # Nav
		"references": Reference.objects.filter(order__in=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18]),
    }
    return render(request, "pages/prices.html", context)

def contact(request):
	submitted = False
	if request.method == 'POST':
		form = InformationRequestForm(request.POST)
		if form.is_valid():
			cd = form.cleaned_data
			con = get_connection('django.core.mail.backends.console.EmailBackend')
			send_mail(
				'Information Request', #subject field caused erros, hardcoding it
				cd['message'],
				cd.get('email', 'noreply@dcu.ie'),
				['ethan.conroy2@mail.dcu.ie'], 
				connection=con
			)
			return HttpResponseRedirect('/contact?submitted=True')
	else:
		form = InformationRequestForm()
		if 'submitted' in request.GET:
			submitted = True
	context = {
		'form': form,
		'page_list': Page.objects.all(),
		'submitted': submitted,
		"references": Reference.objects.filter(order__in=[21]),
	}
	return render(request, 'pages/contact.html', context)

def references(request):
    context = {
        'title': 'References',
        'references': Reference.objects.order_by('order'), 
        'page_list': Page.objects.all(),
    }
    return render(request, 'pages/references.html', context)

def treasure(request, a, b, c):
	rng = random.Random(f"{a}{b}{c}") #This should make a seed value

	farms = ["Bluebell's", "Charleville's", "Mc Donald's", "Clarkson's"]
	animals = ["chickens", "cows", "sheep", "pigs", "goats", "horses", "turkeys"]
	weather = ["sunny", "cloudy", "rainy", "stormy", "windy", "foggy"]
	crops = ["potatoes", "wheat", "barley", "sugarbeet", "carrots", "cabbage", "oats", "turnips"]
	
	report = { #Note: report isnt in the render function so it will need to be called in treasure.html
			"farm": rng.choice(farms),
      "animal": rng.choice(animals), #seeding happens here (i.e this should now be unique to the url)
      "count": rng.randint(1, 100),
      "crop": rng.choice(crops),
      "yield": rng.randint(60, 500),
      "weather" : rng.choice(weather)}
	context = {
		"a": a, "b": b, "c": c	,
		"report": report,
		"page_list": Page.objects.all(),
		"references": Reference.objects.filter(order__in=[18,19]),
		}
	return render(request, 'pages/treasure.html', context)
