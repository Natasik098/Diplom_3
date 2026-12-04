import allure

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть страницу: {url}")
    def open_page(self, url):
        self.driver.get(url)

    @allure.step("Нажать на элемент")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Нажать на элемент через JavaScript")
    def click_element_js(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    @allure.step("Проверить отображение элемента")
    def check_displaying(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.is_displayed()

    @allure.step("Получить атрибут элемента")
    def get_attribute(self, locator, attribute):
        element = self.wait.until(
            EC.presence_of_element_located(locator)
        )
        return element.get_attribute(attribute)

    @allure.step("Получить URL страницы")
    def check_url(self):
        return self.driver.current_url

    @allure.step("Дождаться исчезновения элемента")
    def wait_invisibility(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))