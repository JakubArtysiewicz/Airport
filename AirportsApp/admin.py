from django.contrib import admin
from .models import Country, City, Airport

admin.site.register([Country,City,Airport])