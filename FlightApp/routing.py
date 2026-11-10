from django.urls import path
from .consumers import FlightConsumer

websocket_urlpatterns = [
    path("ws/flights/", FlightConsumer.as_asgi()),
]
