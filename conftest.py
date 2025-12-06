import pytest
from methods import LoginUser, CreateUser, CreateOrder
import requests


@pytest.fixture
def create_login_user():
    create_user = CreateUser()
    login_user = LoginUser()

    email = create_user.email
    password = create_user.password
    name = create_user.name
    create = {'email': email, 'password': password, 'name': name}
    login = {'email': email, 'password': password}

    response = requests.post(f'{create_user.base_url}{create_user.user_reg_url}', data=create)
    token = response.json().get('refreshToken')
    response2 = requests.post(f'{login_user.base_url}{login_user.login_url}', data=login, params=token)

    yield email, password, name

    bearer_token = response2.json().get('accessToken')
    requests.delete(f'{login_user.base_url}{login_user.user_info_url}', headers={'Authorization': bearer_token})

@pytest.fixture
def create_user():
    create_user = CreateUser()

    email = create_user.email
    password = create_user.password
    name = create_user.name
    create = {'email': f'{email}@yandex.ru', 'password': password, 'name': name}
    login_data = {'email': f'{email}@yandex.ru', 'password': password}

    response = requests.post(f'{create_user.base_url}{create_user.user_reg_url}', data=create)
    token = response.json().get('refreshToken')

    yield token, login_data

    response2 = requests.post(f'{create_user.base_url}{create_user.login_url}', data=login_data, params=token)
    bearer_token = response2.json().get('accessToken')
    requests.delete(f'{create_user.base_url}{create_user.user_info_url}', headers={'Authorization': bearer_token})

@pytest.fixture
def create_user_return_empty_pass():
    create_user = CreateUser()

    email = create_user.email
    password = create_user.password
    name = create_user.name
    create = {'email': f'{email}@yandex.ru', 'password': password, 'name': name}
    login_data = {'email': f'{email}@yandex.ru', 'password': ''}

    response = requests.post(f'{create_user.base_url}{create_user.user_reg_url}', data=create)
    token = response.json().get('refreshToken')

    yield token, login_data

    user_data = {'email': f'{email}@yandex.ru', 'password': password}
    response2 = requests.post(f'{create_user.base_url}{create_user.login_url}', data=user_data, params=token)
    bearer_token = response2.json().get('accessToken')
    requests.delete(f'{create_user.base_url}{create_user.user_info_url}', headers={'Authorization': bearer_token})

@pytest.fixture
def create_login_user_return_access_token_and_data():
    create_user = CreateUser()
    login_user = LoginUser()

    email = create_user.email
    password = create_user.password
    name = create_user.name
    create = {'email': f'{email}@yandex.ru', 'password': password, 'name': name}
    login = {'email': f'{email}@yandex.ru', 'password': password}

    response1 = requests.post(f'{create_user.base_url}{create_user.user_reg_url}', data=create)
    token = response1.json().get('refreshToken')
    response2 = requests.post(f'{login_user.base_url}{login_user.login_url}', data=login, params=token)
    bearer_token = response2.json().get('accessToken')

    yield bearer_token, email, password, name

    requests.delete(f'{create_user.base_url}{create_user.user_info_url}', headers={'Authorization': bearer_token})

@pytest.fixture
def create_user_return_user_data():
    create_user = CreateUser()

    email = create_user.email
    password = create_user.password
    name = create_user.name
    create = {'email': f'{email}@yandex.ru', 'password': password, 'name': name}

    response = requests.post(f'{create_user.base_url}{create_user.user_reg_url}', data=create)
    
    yield email, password, name

    user_data = {'email': f'{email}@yandex.ru', 'password': password}
    token = response.json().get('refreshToken')
    response = requests.post(f'{create_user.base_url}{create_user.login_url}', data=user_data, params=token)
    bearer_token = response.json().get('accessToken')
    requests.delete(f'{create_user.base_url}{create_user.user_info_url}', headers={'Authorization': bearer_token})

@pytest.fixture
def get_some_ingredients():
    create_order = CreateOrder()

    response = requests.get(f'{create_order.base_url}{create_order.get_ingredients}')
    list_ingredients = response.json().get('data')
    ids = []
    for list in list_ingredients[:3]:
        ids.append(list['_id'])

    return ids

@pytest.fixture
def create_login_user_return_access_token():
    create_user = CreateUser()
    login_user = LoginUser()

    email = create_user.email
    password = create_user.password
    name = create_user.name
    create = {'email': f'{email}@yandex.ru', 'password': password, 'name': name}
    login = {'email': f'{email}@yandex.ru', 'password': password}

    response1 = requests.post(f'{create_user.base_url}{create_user.user_reg_url}', data=create)
    token = response1.json().get('refreshToken')
    response2 = requests.post(f'{login_user.base_url}{login_user.login_url}', data=login, params=token)
    bearer_token = response2.json().get('accessToken')

    yield bearer_token

    requests.delete(f'{create_user.base_url}{create_user.user_info_url}', headers={'Authorization': bearer_token})

@pytest.fixture
def get_some_incorrect_ingredients():
    create_order = CreateOrder()

    response = requests.get(f'{create_order.base_url}{create_order.get_ingredients}')
    list_ingredients = response.json().get('data')
    ids = []
    for list in list_ingredients[:3]:
        original_id = list['_id']
        incorrect_id = original_id.replace('0', '5')
        ids.append(incorrect_id)

    return ids

@pytest.fixture
def create_some_orders(get_some_ingredients, create_login_user_return_access_token):
    create_order = CreateOrder()
    token = create_login_user_return_access_token
    ids = get_some_ingredients

    for ingredient in ids:
        payload = {"ingredients": [ingredient]}
        requests.post(f'{create_order.base_url}{create_order.order_url}', data=payload, headers={'Authorization': token})

    return token
