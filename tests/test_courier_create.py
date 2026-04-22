import allure
import requests
import pytest

from helpers import make_url
from constants import create_courier, existing_courier, incomplete_payload

class TestCourierCreate:
    @allure.title('Создания курьера')
    @allure.description('Создание курьера используя случайное значение')
    def test_can_create_courier(self, courier):
        response = requests.post(make_url(create_courier), data=courier)
        assert response.status_code == 201 and response.json()['ok'] == True

    @allure.title('Проверка создания существующего курьера')
    @allure.description('Используем данные существующего курьера, пытаемся создать заново')
    def test_create_existing_courier(self):
        response = requests.post(make_url(create_courier), data=existing_courier)
        assert response.status_code == 409 and response.text == '{"code":409,"message":"Этот логин уже используется. Попробуйте другой."}'

    @allure.title('Cоздания курьера c неполными данными')
    @allure.description('Создание курьера только различными неполными данными: {payload}')
    @pytest.mark.parametrize('payload', incomplete_payload)
    def test_create_courier_wrong_payload(self, payload):
        response = requests.post(make_url(create_courier), data=payload)
        assert response.status_code == 400 and response.text == '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'