import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User=get_user_model()
@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture(scope="class")
def test_user(django_db_setup,django_db_blocker):
    with django_db_blocker .unblock():
        user=User.objects.create_user(
            username="kavya",
            password="1234",
            email="kavya@email.com"
        )
        yield user

    with django_db_blocker.unblock():
        user.delete()
