import allure
import requests


from helpers import make_url
from constants import orders_list

class TestOrdersGet:
    @allure.title('Получение списка заказов')
    @allure.description('Запрашиваем список заказов без параметров, проверяем код ответа и наличие ключа orders в ответе')
    def test_orders_get(self):
        response = requests.get(make_url(orders_list))
        data = response.json()
        assert response.status_code == 200 and 'orders' in data
