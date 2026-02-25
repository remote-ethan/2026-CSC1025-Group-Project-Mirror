from django.contrib import admin
from .models import Page, Country, Resource, Price

admin.site.register(Page)
admin.site.register(Country)
admin.site.register(Resource)
admin.site.register(Price)