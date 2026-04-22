import allure
import requests

from helpers import make_url
from constants import courier_login, existing_courier, incomplete_payload

class TestCourierLogin:
    @allure.title('Логин курьера')
    @allure.description('Используем существующего курьера, проверяем логин и совпадение id')
    def test_courier_login(self):
        payload = {
            "login": existing_courier['login'],
            "password": existing_courier['password']
        }
        response = requests.post(make_url(courier_login), data=payload)
        assert response.status_code == 200 and response.json()['id'] == existing_courier['id']

    @allure.title('Логин курьера неполными данными')
    @allure.description('Используем неполный payload для проверки негативного сценария')
    def test_courier_login_incomplete_payload(self):
        payload = { "login": "somename", "password": "" }
        response = requests.post(make_url(courier_login), data=payload)
        assert response.status_code == 400 and response.text == '{"code":400,"message":"Недостаточно данных для входа"}'


    @allure.title('Логин курьера некорректные данные')
    @allure.description('Используем некоректный пароль в payload для проверки негативного сценария')
    def test_courier_login_incorrect_payload(self):
        payload = {
            "login": existing_courier['login'],
            "password": existing_courier['password'] + 'asdsad'
        }
        response = requests.post(make_url(courier_login), data=payload)
        assert response.status_code == 404 and response.text == '{"code":404,"message":"Учетная запись не найдена"}'

    @allure.title('Логин несуществующего курьера')
    @allure.description('Используем случайного курьера для проверки')
    def test_courier_login_unexisted(self, courier):
        payload = {
            "login": courier['login'],
            "password": courier['password']
        }
        response = requests.post(make_url(courier_login), data=payload)
        assert response.status_code == 404 and response.text == '{"code":404,"message":"Учетная запись не найдена"}'