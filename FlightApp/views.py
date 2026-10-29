from django.shortcuts import render
from .models import Flight


def flights_view(request):
    flights = Flight.objects.all()

    context = {
        "flights": flights,
    }

    return render(request, "FlightApp/flights/flights.html", context)
