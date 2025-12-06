import allure
from methods import GetUserOrders
from data import ErrorsText


class TestGetUserOrders:
    
    @allure.title('Проверка получения всех заказов пользователя с авторизацией')
    def test_get_user_orders_auth(self, create_some_orders):
        get_user_orders = GetUserOrders()
        token = create_some_orders

        response = get_user_orders.get_get_user_orders_auth(token)
        count_orders = 0
        for order in response.json()['orders']:
            if 'ingredients' in order:
                count_orders += 1    
        assert response.status_code == 200 and count_orders == 3, (
            f'status_code = {response.status_code}, response = {response.json()}')
        
    @allure.title('Проверка получения всех заказов пользователя без авторизации')
    def test_get_user_orders_unauth(self):
        get_user_orders = GetUserOrders()

        response = get_user_orders.get_get_user_orders_unauth()
        assert response.status_code == 401 and response.json().get('message') == ErrorsText.unauth, (
            f'status_code = {response.status_code}, response = {response.json()}')