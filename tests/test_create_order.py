import allure
from methods import CreateOrder
from data import ErrorsText


class TestCreateOrder:

    @allure.title('Проверка создания заказа с авторизацией и ингредиентами')
    def test_create_order_auth(self, get_some_ingredients, create_login_user_return_access_token):
        create_order = CreateOrder()
        ids = get_some_ingredients
        token = create_login_user_return_access_token

        response = create_order.post_create_order_auth(token, ids)
        assert response.status_code == 200 and response.json()['order']['ingredients'] is not None, (
            f'status_code = {response.status_code}, response = {response.json()}')
        
    @allure.title('Проверка создания заказа без авторизации с ингредиентами')
    def test_create_order_unauth(self, get_some_ingredients):
        create_order = CreateOrder()
        ids = get_some_ingredients

        response = create_order.post_create_order_unauth(ids)
        assert response.status_code == 200 and 'ingredients' not in response.json()['order'], (
            f'status_code = {response.status_code}, response = {response.json()}')
        
    @allure.title('Проверка создания заказа с авторизацией без ингредиентов')
    def test_create_order_auth_without_ingr(self, create_login_user_return_access_token):
        create_order = CreateOrder()
        token = create_login_user_return_access_token

        response = create_order.post_create_order_auth_without_ingr(token)
        assert response.status_code == 400 and response.json().get('message') == ErrorsText.create_order_without_ingr, (
            f'status_code = {response.status_code}, response = {response.json()}')
        
    @allure.title('Проверка создания заказа с авторизацией и некорректным ID ингредиентов')
    def test_create_order_auth_incorrect_ids(self, get_some_incorrect_ingredients, create_login_user_return_access_token):
        create_order = CreateOrder()
        ids = get_some_incorrect_ingredients
        token = create_login_user_return_access_token

        response = create_order.post_create_order_auth_incorrect_ids(token, ids)
        assert response.status_code == 400 and response.json().get('message') == ErrorsText.create_order_incorrect_ids, (
            f'status_code = {response.status_code}, response = {response.json()}')