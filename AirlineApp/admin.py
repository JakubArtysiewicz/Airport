from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Airline

@admin.register(Airline)
class AirlineAdmin(ModelAdmin):
    pass
