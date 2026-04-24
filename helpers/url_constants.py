class URLConstants:
    api_url = 'https://qa-scooter.praktikum-services.ru'
    create_courier = '/api/v1/courier'
    courier_login = '/api/v1/courier/login'
    create_order = '/api/v1/orders'
    orders_list = '/api/v1/orders'
    delete_courier = '/api/v1/courier/'


    def make_url(self, path):
        return f"{self.api_url}{path}"
    
    def get_create_courier_url(self):
        return self.make_url(self.create_courier)

    def get_courier_login_url(self):
        return self.make_url(self.courier_login)

    def get_create_order_url(self):
        return self.make_url(self.create_order)

    def get_orders_list_url(self):
        return self.make_url(self.orders_list)
    
    def get_delete_courier_url(self, id):
        return self.make_url(f'{self.delete_courier}{str(id)}')
