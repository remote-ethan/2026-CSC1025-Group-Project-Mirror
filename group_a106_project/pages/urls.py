from django.urls import path
from . import views

urlpatterns = [
<<<<<<< HEAD
=======
    path('contact/', views.contact, name='contact'),
>>>>>>> feature-ethan
    path("prices/", views.prices, name="prices"),
    path("", views.index, {"pagename": "home"}, name="home"),
    path("<str:pagename>/", views.index, name="index"),
]