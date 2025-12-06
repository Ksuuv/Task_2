import allure
from methods import UpdateUser
from data import ErrorsText


class TestUpdateUser:

    @allure.title('Проверка обновления данных пользователя с авторизацией')
    def test_update_user_info_auth(self, create_login_user_return_access_token_and_data):
        update_user = UpdateUser()
        token, email, password, name = create_login_user_return_access_token_and_data

        email_change = f'{email + "a"}'
        password_change = f'{password + "a"}'
        name_change = f'{name + "a"}'
        response = update_user.patch_update_user_info_auth(token, email_change, password_change, name_change)
        assert response.status_code == 200 and response.json()['user']['email'] == f'{email_change}@yandex.ru' and response.json()['user']['name'] == name_change, (
            f'status_code = {response.status_code}, response = {response}')
        
    @allure.title('Проверка обновления данных пользователя без авторизации')
    def test_update_user_info_unauth(self, create_user_return_user_data):
        update_user = UpdateUser()
        errors_text = ErrorsText()
        email, password, name = create_user_return_user_data

        email_change = f'{email + "a"}'
        password_change = f'{password + "a"}'
        name_change = f'{name + "a"}'
        response = update_user.patch_update_user_info_unauth(email_change, password_change, name_change)
        assert response.status_code == 401 and response.json().get('message') == errors_text.unauth, (
            f'status_code = {response.status_code}, response = {response.json()}')
        