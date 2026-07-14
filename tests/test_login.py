#  pytest -v --tb=short

# pip install pytest-html
# pytest --html=report.html

# pip install allure-pytest
# pytest --alluredir=allure-results
# allure serve allure-results


import requests
import allure

from tests.conftest import invalid_credentials
from utils.api_client import APIClient
from utils.helpers import assert_response_status

@allure.epic('Авторизация')
@allure.feature('Авторизация по паролю')
class TestLoginPassword:
    @allure.title('Успешная авторизация для старых устройств')
    @allure.description("""Здесь может быть описание тест-кейса
    ---------------
    Ну сами что-нибудь придумаете""")
    def test_login_success(self, valid_credentials):
        client = APIClient()
        login, password = valid_credentials
        response = client.login(login, password)
        assert_response_status(response, 200)


    @allure.title('Неуспешная авторизация для старых устройств')
    @allure.description("""Здесь может быть описание тест-кейса
    ---------------
    Ну сами что-нибудь придумаете""")
    def test_login_failed_invalid_password(self, invalid_credentials):
        client = APIClient()
        login, password = invalid_credentials
        response = client.login(login, password)
        assert_response_status(response, 403)


    @allure.title('Успешная авторизация для новых устройств')
    @allure.description("""Здесь может быть описание тест-кейса
    ---------------
    Ну сами что-нибудь придумаете""")
    def test_login_v2_success(self, valid_credentials):
        client = APIClient()
        login, password = valid_credentials
        response = client.login_v2(login, password)
        assert_response_status(response, 200)


    @allure.title('Неуспешная авторизация для новых устройств')
    @allure.description("""Здесь может быть описание тест-кейса
    ---------------
    Ну сами что-нибудь придумаете""")
    def test_login_v2_failed_invalid_password(self, invalid_credentials):
        client = APIClient()
        login, password = invalid_credentials
        response = client.login_v2(login, password)
        assert_response_status(response, 403)