from django.shortcuts import render
from .models import Page, Price


def index(request, pagename="home"):
    # Make permalink match your DB format: "/about/", "/team/", "/home/" etc
    permalink = f"/{pagename}/"

    pg = Page.objects.get(permalink=permalink)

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
        "page_list": Page.objects.all(),  # <-- THIS fixes the missing nav items
    }
    return render(request, "pages/prices.html", context)