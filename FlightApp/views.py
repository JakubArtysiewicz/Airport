from django.shortcuts import render
from django.views.decorators.http import require_GET

from .models import Flight


@require_GET
def flights_view(request):
    flights = Flight.objects.all()

    context = {
        "flights": flights,
    }

    return render(request, "FlightApp/flights/flights.html", context)
