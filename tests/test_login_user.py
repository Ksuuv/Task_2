import allure
from methods import LoginUser
from data import ErrorsText


class TestLoginUser:

    @allure.title('Проверка авторизации пользователя')
    def test_login_user(self, create_user):
        login_user = LoginUser()
        errors_text = ErrorsText()
        token, login_data = create_user

        response = login_user.post_login_user(token, login_data)
        assert response.status_code == 200 and response.json().get('success') == errors_text.txt_true, (
            f'status_code = {response.status_code}, response = {response.json()}')
        
    @allure.title('Проверка авторизации пользователя без пароля')
    def test_login_user_incorrect_login_pass(self, create_user_return_empty_pass):
        login_user = LoginUser()
        errors_text = ErrorsText()
        token, login_data = create_user_return_empty_pass

        response = login_user.post_login_user_incorrect_login_pass(token, login_data)
        assert response.status_code == 401 and response.json().get('message') == errors_text.not_enough_data_enter, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')
        
