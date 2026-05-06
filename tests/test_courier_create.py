import allure
import requests
import pytest

from helpers.url_constants import URLConstants
from helpers.payloads import existing_courier, incomplete_payload, courier

class TestCourierCreate:
    url = None

    @classmethod
    def setup_class(cls):
        urlConst = URLConstants()
        cls.url = urlConst.get_create_courier_url()

    @allure.title('Создания курьера')
    @allure.description('Создание курьера используя случайное значение')
    def test_can_create_courier(self, clean_created_courier):
        payload = courier()
        clean_created_courier(payload['login'], payload['password'])
        with allure.step(f'Запрос к апи: {self.url} c payload: {payload}'):
            response = requests.post(self.url, data=payload)
        assert response.status_code == 201 and response.json()['ok'] == True

    @allure.title('Проверка создания существующего курьера')
    @allure.description('Используем данные существующего курьера, пытаемся создать заново')
    def test_create_existing_courier(self):
        with allure.step(f'Запрос к апи: {self.url} c payload: {existing_courier}'):
            response = requests.post(self.url, data=existing_courier)
        assert response.status_code == 409 and response.text == '{"code":409,"message":"Этот логин уже используется. Попробуйте другой."}'

    @allure.title('Cоздания курьера c неполными данными')
    @allure.description('Создание курьера только различными неполными данными: {payload}')
    @pytest.mark.parametrize('payload', incomplete_payload)
    def test_create_courier_wrong_payload(self, payload):
        with allure.step(f'Запрос к апи: {self.url} c payload: {payload}'):
            response = requests.post(self.url, data=payload)
        assert response.status_code == 400 and response.text == '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'