import random

import factory

from AirportsApp.models import Country, Continents, City, Airport


class CountryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Country

    country_name = factory.Sequence(lambda n: f"TestCountry{n}")

    country_code = factory.Sequence(lambda n: f"TC{n}")

    continent_name = factory.LazyFunction(lambda: random.choice(Continents.values))


class CityFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = City

    city_name = factory.Sequence(lambda n: f"TestCity{n}")

    city_code = factory.Sequence(lambda n: f"T{n:02d}")

    city_state = factory.Sequence(lambda n: f"TestState{n}")

    country = factory.SubFactory(CountryFactory)


class AirportFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Airport

    airport_name = factory.Sequence(lambda n: f"TestAirport{n}")

    airport_city = factory.SubFactory(CityFactory)
