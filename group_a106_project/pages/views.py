from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.core.mail import send_mail, get_connection
from django.shortcuts import get_object_or_404

from .models import Page, Price
from .forms import InformationRequestForm


def index(request, pagename="home"):
    permalink = f"/{pagename}/"
    pg = get_object_or_404(Page, permalink=permalink)
    context = {
        "title": pg.title,
        "content": pg.bodytext,
        "page_list": Page.objects.all(),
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
				cd['subject'],
				cd['message'],
				cd.get('email', 'noreply@dcu.ie'),
				['student@dcu.ie'], # change this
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