from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Airline


@admin.register(Airline)
class AirlineAdmin(ModelAdmin):
    # search_fields = ["country_name", "country_code", "continent_name"]
    # list_display = ["country_name", "country_code", "continent_name"]
    # list_filter = ["country_name", "country_code", "continent_name"]
    # ordering = ["country_name"]
    pass
