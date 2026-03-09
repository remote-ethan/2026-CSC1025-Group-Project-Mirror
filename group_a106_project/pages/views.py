from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.core.mail import send_mail, get_connection

from .models import Page, Price, Reference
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


def prices(request):
    context = {
        "title": "Prices",
        "prices": Price.objects.all(),
        "page_list": Page.objects.all(),  # Nav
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
		'submitted': submitted
	}
	return render(request, 'pages/contact.html', context)

def references(request):
    context = {
        'title': 'References',
        'references': Reference.objects.order_by('order'), 
        'page_list': Page.objects.all(),
    }
    return render(request, 'pages/references.html', context)

def hidden_treasure(request, first, second, third):
    values = [first, second, third]

    if all(v.isdigit() for v in values):
        nums = [int(v) for v in values]
        score = (nums[0] * nums[1]) + nums[2]

        if score < 20:
            rating = "Low"
        elif score < 50:
            rating = "Medium"
        else:
            rating = "High"

        return render(request, "pages/hidden_treasure.html", {
            "mode": "numbers",
            "score": score,
            "rating": rating,
            "first": first,
            "second": second,
            "third": third
        })

    code = (first + second + third).upper()

    crop_map = {
        "WHE": "Wheat",
        "RIC": "Rice",
        "CRN": "Corn",
        "MLK": "Milk",
        "DSL": "Diesel",
        "FER": "Fertiliser",
    }

    suggestion = crop_map.get(code, "Unknown Agricultural Resource")

    return render(request, "pages/hidden_treasure.html", {
        "mode": "letters",
        "code": code,
        "suggestion": suggestion,
        "first": first,
        "second": second,
        "third": third
    })
