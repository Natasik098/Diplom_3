import allure

from selenium.webdriver.support.ui import WebDriverWait
from pages.main_page import MainPage
from pages.constructor_page import ConstructorPage
from locators import INGREDIENT_MODAL_TITLE
from contains import FEED_URL, BASE_URL

@allure.suite("Проверки конструктора заказов")
class TestConstructor:

    @allure.title("Переход в конструктор заказов")
    def test_open_constructor(self, driver):

        main_page = MainPage(driver)

        main_page.click_orders_feed()
        main_page.click_constructor()
        WebDriverWait(driver, 10).until(lambda driver: driver.current_url.endswith("/"))
        
        assert main_page.check_url() == f"{BASE_URL}/", ("Не удалось перейти в конструктор заказов")

    @allure.title("Переход в ленту заказов")
    def test_open_orders_feed(self, driver):

        main_page = MainPage(driver)
        main_page.click_orders_feed()

        assert "/feed" in driver.current_url, ("Не удалось перейти в ленту заказов")

    @allure.title("Открытие модального окна ингредиента")
    def test_open_ingredient_modal(self, driver):

        constructor_page = ConstructorPage(driver)

        constructor_page.click_ingredient()

        assert constructor_page.check_displaying(
            INGREDIENT_MODAL_TITLE
        ), "Модальное окно ингредиента не открылось"

    @allure.title("Закрытие модального окна ингредиента")
    def test_close_ingredient_modal(self, driver):

        constructor_page = ConstructorPage(driver)

        constructor_page.click_ingredient()
        constructor_page.close_modal()

        assert constructor_page.wait_invisibility(INGREDIENT_MODAL_TITLE) is None

    @allure.title("Увеличение счётчика после добавления ингредиента")
    def test_ingredient_counter_increases(self, driver):

        constructor_page = ConstructorPage(driver)

        before_counter = constructor_page.get_bun_counter_value()

        constructor_page.add_ingredient_to_basket()

        after_counter = constructor_page.get_bun_counter_value()

        assert after_counter > before_counter, ("Счётчик ингредиента не увеличился")