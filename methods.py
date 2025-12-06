import requests
import random
import string
import urls
import allure


class UserClient:
    def __init__(self):
        self.base_url = urls.base_url
        self.user_reg_url = urls.user_reg_url
        self.login_url = urls.login_url
        self.user_info_url = urls.user_info_url
        self.order_url = urls.order_url
        self.all_orders_url = urls.all_orders_url
        self.get_ingredients = urls.get_ingredients

    @staticmethod
    @allure.step('Метод для генерации строк')
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    email = generate_random_string(10)
    password = generate_random_string(10)
    name = generate_random_string(10)


class CreateUser(UserClient):
    
    @allure.step('Метод создания пользователя')
    def post_create_user(self):
        payload = {"email": f'{self.email}@yandex.ru', "password": self.password, "name": self.name}
        response = requests.post(f'{self.base_url}{self.user_reg_url}', data=payload)
        return response
    
    @allure.step('Метод создания двух одинаковых пользователей')
    def post_creating_same_user(self):
        payload = {"email": f'{self.email}@yandex.ru', "password": self.password, "name": self.name}
        requests.post(f'{self.base_url}{self.user_reg_url}', data=payload)
        response = requests.post(f'{self.base_url}{self.user_reg_url}', data=payload)
        return response
    
    @allure.step('Метод создания пользователя без пароля')
    def post_creating_user_without_pass(self):
        payload = {"email": f'{self.email}@yandex.ru', "password": "", "name": self.name}
        response = requests.post(f'{self.base_url}{self.user_reg_url}', data=payload)
        return response
    

class LoginUser(UserClient):
    
    @allure.step('Метод авторизации пользователя')
    def post_login_user(self, token, user):
        response = requests.post(f'{self.base_url}{self.login_url}', data=user, params=token)
        return response
    
    @allure.step('Метод авторизации пользователя с неверным логином и паролем')
    def post_login_user_incorrect_login_pass(self, token, user):
        response = requests.post(f'{self.base_url}{self.login_url}', data=user, params=token)
        return response
    
    
class UpdateUser(UserClient):

    @allure.step('Метод обновления данных пользователя с авторизацией')
    def patch_update_user_info_auth(self, token, email, password, name):
        payload = {"email": f'{email}@yandex.ru', "password": password, "name": name}
        response = requests.patch(f'{self.base_url}{self.user_info_url}', data=payload, headers={'Authorization': token})
        return response
    
    @allure.step('Метод обновления данных пользователя без авторизации')
    def patch_update_user_info_unauth(self, email, password, name):
        payload = {"email": f'{email}@yandex.ru', "password": password, "name": name}
        response = requests.patch(f'{self.base_url}{self.user_info_url}', data=payload)
        return response
    
    
class CreateOrder(UserClient):

    @allure.step('Метод создания заказа с авторизацией и ингредиентами')
    def post_create_order_auth(self, token, ids):
        payload = {"ingredients": ids}
        response = requests.post(f'{self.base_url}{self.order_url}', data=payload, headers={'Authorization': token})
        return response
    
    @allure.step('Метод создания заказа без авторизации с ингредиентами')
    def post_create_order_unauth(self, ids):
        payload = {"ingredients": ids}
        response = requests.post(f'{self.base_url}{self.order_url}', data=payload)
        return response
    
    @allure.step('Метод создания заказа с авторизацией без ингредиентов')
    def post_create_order_auth_without_ingr(self, token):
        payload = {"ingredients": ''}
        response = requests.post(f'{self.base_url}{self.order_url}', data=payload, headers={'Authorization': token})
        return response
    
    @allure.step('Метод создания заказа с авторизацией и некорректным ID ингредиентов')
    def post_create_order_auth_incorrect_ids(self, token, ids):
        payload = {"ingredients": ids}
        response = requests.post(f'{self.base_url}{self.order_url}', data=payload, headers={'Authorization': token})
        return response
    
    
class GetUserOrders(UserClient):

    @allure.step('Метод получения всех заказов пользователя с авторизацией')
    def get_get_user_orders_auth(self, token):
        response = requests.get(f'{self.base_url}{self.order_url}', headers={'Authorization': token})
        return response
    
    @allure.step('Метод получения всех заказов пользователя без авторизации')
    def get_get_user_orders_unauth(self):
        response = requests.get(f'{self.base_url}{self.order_url}')
        return response