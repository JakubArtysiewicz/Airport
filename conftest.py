import pytest
from AirportsApp.tests.factories import CountryFactory


@pytest.fixture
def country(db):
    return CountryFactory()
