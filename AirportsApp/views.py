from django.shortcuts import render

from .models import Airport, Country


def dashboard_callback(request, context):
    context.update(
        {
            "airports_count": Airport.objects.count(),
            "countries_count": Country.objects.count(),
        }
    )

    return context
