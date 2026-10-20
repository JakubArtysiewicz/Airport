from django.contrib import admin
from .models import Country, City, Airport

admin.register(Country,City,Airport)