from django.urls import path
from . import views

urlpatterns = [
    path('contact/', views.contact, name='contact'),
    path("prices/", views.prices, name="prices"),
    path("", views.index, {"pagename": "home"}, name="home"),
    path('about/', views.about, name='about'),
    path('references/', views.references, name='references'),
    path('<str:a>/<str:b>/<str:c>/', views.treasure, name='treasure'),
    path("<str:pagename>/", views.index, name="index"),
]