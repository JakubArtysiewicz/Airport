import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_flight_view_accepts_get(client):
    response = client.get(reverse("flights"))

    assert response.status_code == 200


@pytest.mark.django_db
def test_flight_view_rejects_post(client):
    response = client.post(reverse("flights"))

    assert response.status_code == 405
