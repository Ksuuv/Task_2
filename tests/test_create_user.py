import allure
from methods import CreateUser
from data import ErrorsText


class TestCreateUser:

    @allure.title('Проверка создания пользователя')
    def test_create_user(self):
        create_user = CreateUser()
        errors_text = ErrorsText()

        response = create_user.post_create_user()
        assert response.status_code == 200 and response.json().get('success') == errors_text.txt_true, (
            f'status_code = {response.status_code}, response = {response.json()}')
        
    @allure.title('Проверка создания двух одинаковых пользователей')
    def test_creating_same_user(self):
        create_user = CreateUser()
        errors_text = ErrorsText()

        response = create_user.post_creating_same_user()
        assert response.status_code == 403 and response.json()['message'] == errors_text.login_already_used, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')
        
    @allure.title('Проверка создания пользователя без пароля')
    def test_creating_courier_without_pass(self):
        create_user = CreateUser()
        errors_text = ErrorsText()

        response = create_user.post_creating_user_without_pass()
        assert response.status_code == 403 and response.json()['message'] == errors_text.not_enough_data_account, (
            f'status_code = {response.status_code}, message = {response.json().get('message')}')
