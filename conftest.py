import pytest
import requests

from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions

from data import generate_user_data

BASE_URL = "https://stellarburgers.education-services.ru"

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):

    if request.param == "chrome":
        options = ChromeOptions()
        browser = webdriver.Chrome(options=options)

    else:
        options = FirefoxOptions()
        options.binary_location = r"C:\Firefox\Firefox\firefox.exe"
        browser = webdriver.Firefox(options=options)

    browser.get(BASE_URL)

    yield browser

    browser.quit()

@pytest.fixture
def new_user():

    user_data = generate_user_data()

    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=user_data
    )

    assert response.status_code == 200, (
        f"Не удалось создать пользователя: {response.text}"
    )

    response_data = response.json()

    user_data["accessToken"] = response_data["accessToken"]
    user_data["refreshToken"] = response_data["refreshToken"]

    yield user_data

    requests.delete(
        f"{BASE_URL}/api/auth/user",
        headers={
            "Authorization": user_data["accessToken"]
        }
    )

@pytest.fixture
def login_user(driver, new_user):

    driver.get(BASE_URL)

    driver.execute_script(
        "window.localStorage.setItem(arguments[0], arguments[1]);",
        "accessToken",
        new_user["accessToken"]
    )

    driver.execute_script(
        "window.localStorage.setItem(arguments[0], arguments[1]);",
        "refreshToken",
        new_user["refreshToken"]
    )

    driver.refresh()

    return new_user