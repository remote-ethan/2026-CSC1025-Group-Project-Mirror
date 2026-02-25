from django.contrib import admin
from .models import Country, Resource, Price

admin.site.register(Country)
admin.site.register(Resource)
admin.site.register(Price)