from django.urls import path
from . import views

urlpatterns = [
    path("countries/", views.country_views, name="countries"),
    path("cities/", views.city_views, name="cities"),
    path("cities/<int:city_id>/flights/", views.city_flights, name="city_flights"),
]
