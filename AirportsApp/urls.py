from django.urls import path
from . import views

urlpatterns = [
    path("countries/", views.country_views, name="countries"),
    path("cities/", views.city_views, name="cities"),
]
