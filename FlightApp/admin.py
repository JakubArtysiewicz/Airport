from django.contrib import admin
from .models import Flight
from unfold.admin import ModelAdmin


@admin.register(Flight)
class FlightAdmin(ModelAdmin):
    pass
