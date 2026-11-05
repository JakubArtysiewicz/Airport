import pytest
from AirportsApp.tests.factories import CountryFactory, CityFactory, AirportFactory
from FlightApp.tests.factories import FlightFactory


@pytest.fixture
def country(db):
    return CountryFactory()


@pytest.fixture
def city(db):
    return CityFactory()


@pytest.fixture
def airport(db):
    return AirportFactory()


@pytest.fixture
def flight(db):
    return FlightFactory()
