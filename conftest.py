from faker import Faker
import pytest

@pytest.fixture(autouse=True)
def courier():
    faker = Faker()
    return {
        "login": faker.name(),
        "password": faker.password(),
        "firstName": faker.name()
    }

@pytest.fixture(autouse=True)
def order():
    faker = Faker()
    return {
        "firstName": faker.first_name(),
        "lastName": faker.last_name(),
        "address": faker.address(),
        "metroStation": 'Парк культуры',
        "phone": faker.phone_number(),
        "rentTime": 20,
        "deliveryDate": faker.future_date().isoformat(),
        "comment": faker.text(100)
    }
    