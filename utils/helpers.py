import allure


@allure.step('Проверка статус-кода у ответа сервера')
def assert_response_status(response, expected_status):
    assert response.status_code == expected_status