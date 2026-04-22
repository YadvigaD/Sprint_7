api_url = 'https://qa-scooter.praktikum-services.ru'

create_courier = '/api/v1/courier'
courier_login = '/api/v1/courier/login'
create_order = '/api/v1/orders'
orders_list = '/api/v1/orders'


existing_courier = {
    'login': 'testcourierlogin',
    'password': '1234',
    'firstName': 'Тест',
    'id': 736078
}

color_variants = [[], ['BLACK'], ['GRAY'], ['BLACK', 'GRAY']]
incomplete_payload = [{ "login": "somename", "password": "" }, {"login": "", "pasword": "1234"}]