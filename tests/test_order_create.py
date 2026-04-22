import allure
import requests
import pytest

from helpers import make_url
from constants import create_order, color_variants

class TestOrderCreate:
    @allure.title('Создание заказа')
    @allure.description('Создание заказа с различными вариантами цветов')
    @pytest.mark.parametrize('color', color_variants)
    def test_order_create(self, color, order):
        if (len(color) > 0):
            order['color'] = color
        response = requests.post(make_url(create_order), data=order)
        assert response.status_code == 201 and 'track' in response.json()
