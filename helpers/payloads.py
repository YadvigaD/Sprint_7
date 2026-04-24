from faker import Faker

existing_courier = {
    'login': 'testcourierlogin',
    'password': '1234',
    'firstName': 'Тест',
    'id': 736078
}

color_variants = [[], ['BLACK'], ['GRAY'], ['BLACK', 'GRAY']]
incomplete_payload = [{ "login": "somename", "password": "" }, {"login": "", "pasword": "1234"}]

def courier():
    faker = Faker()
    return {
        "login": faker.name(),
        "password": faker.password(),
        "firstName": faker.name()
    }

def order(color):
    faker = Faker()
    return {
        "firstName": faker.first_name(),
        "lastName": faker.last_name(),
        "address": faker.address(),
        "metroStation": 'Парк культуры',
        "phone": faker.phone_number(),
        "rentTime": 20,
        "deliveryDate": faker.future_date().isoformat(),
        "comment": faker.text(100),
        "color": color
    }
    