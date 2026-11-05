# import factory
# from datetime import timedelta
# from django.utils import timezone
#
# from FlightApp.models import Flight, FlightStatus
# from AirportsApp.models import Airport, SystemAirport
#
# from AirportsApp.tests.factories.airport_factory import AirportFactory
#
#
# class FlightFactory(factory.django.DjangoModelFactory):
#     class Meta:
#         model = Flight
#
#     flight_name = factory.Sequence(lambda n: f"TestFlight{n}")
#
#     flight_airline = None
#
#     flight_start_airport = factory.LazyFunction(
#         lambda: SystemAirport.objects.get(pk=1).current_airport
#     )
#
#     flight_end_airport = factory.SubFactory(AirportFactory)
#
#     flight_status = FlightStatus.PLANNED
#
#     flight_start_date = factory.LazyFunction(
#         lambda: timezone.now() + timedelta(hours=2)
#     )
#
#     flight_end_date = factory.LazyAttribute(
#         lambda obj: obj.flight_start_date + timedelta(hours=3)
#     )
