import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.binary_location = r"C:\Firefox\Firefox\firefox.exe"

    browser = webdriver.Firefox(options=options)
    browser.get("https://stellarburgers.education-services.ru")

    yield browser

    browser.quit()