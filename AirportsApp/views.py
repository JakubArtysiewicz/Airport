from django.shortcuts import render
from django.views.decorators.http import require_GET

from .models import Airport, Country, SystemAirport, City


def dashboard_callback(context):
    system_airport = SystemAirport.objects.filter(pk=1).first()

    airports_count = (
        Airport.objects.exclude(pk=system_airport.current_airport_id).count()
        if system_airport
        else Airport.objects.count()
    )

    context.update(
        {
            "airports_count": airports_count,
            "countries_count": Country.objects.count(),
            "system_airport": system_airport,
        }
    )

    return context


@require_GET
def country_views(request):
    countries = Country.objects.all()
    context = {
        "countries": countries,
    }

    return render(request, "AirportsApp/countries/countries.html", context)


@require_GET
def city_views(request):
    cities = City.objects.all()
    context = {
        "cities": cities,
    }
    return render(request, "AirportsApp/cities/cities.html", context)
