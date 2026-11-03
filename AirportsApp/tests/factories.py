import random

import factory

from AirportsApp.models import Country, Continents


class CountryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Country

    country_name = factory.Sequence(lambda n: f"TestCountry{n}")

    country_code = factory.Sequence(lambda n: f"TC{n}")

    continent_name = factory.LazyFunction(lambda: random.choice(Continents.values))
