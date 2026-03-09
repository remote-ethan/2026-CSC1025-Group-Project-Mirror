from django.urls import path
from . import views

urlpatterns = [
    path('contact/', views.contact, name='contact'),
    path("prices/", views.prices, name="prices"),
    path("<str:first>/<str:second>/<str:third>/", views.hidden_treasure, name="hidden_treasure"),
    path("", views.index, {"pagename": "home"}, name="home"),
    path("<str:pagename>/", views.index, name="index"),
]