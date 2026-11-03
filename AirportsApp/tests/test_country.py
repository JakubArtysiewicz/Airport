import pytest

from AirportsApp.models import Country, Continents


@pytest.mark.django_db
class TestCountry:
    def test_country_exists(self, country):
        assert country.pk is not None

    def test_country_name(self, country):
        assert country.country_name.startswith("TestCountry")

    def test_country_code(self, country):
        assert country.country_code.startswith("TC")

    def test_country_continent(self, country):
        assert country.continent_name in Continents.values

    def test_country_str(self, country):
        assert str(country) == country.country_name

    def test_create_multiple_countries(self):
        countries = [
            Country.objects.create(
                country_name=f"Country{i}",
                country_code=f"XX{i}",
                continent_name=Continents.EUROPE,
            )
            for i in range(3)
        ]

        assert Country.objects.count() == 3
        assert len(countries) == 3
