import allure

from selenium.webdriver.support.ui import WebDriverWait

from pages.main_page import MainPage
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage

def create_order(driver):

    constructor_page = ConstructorPage(driver)

    constructor_page.add_ingredient_to_basket()
    constructor_page.click_on_order_place_button()

    constructor_page.wait_order_success()

    order_number = constructor_page.get_order_number()

    constructor_page.close_order_modal()

    return order_number

@allure.suite("Проверки ленты заказов")
class TestOrderCreation:

    @allure.title("Увеличение счётчика заказов за всё время")
    @allure.description("Создаём заказ и проверяем увеличение общего количества заказов.")
    def test_total_orders_count_increases(self, driver, login_user):

        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_orders_feed()

        old_count = order_feed_page.get_total_orders_count()

        main_page.click_constructor()

        create_order(driver)

        main_page.click_orders_feed()

        WebDriverWait(driver, 30).until(lambda driver: (order_feed_page.get_total_orders_count() > old_count))

        new_count = order_feed_page.get_total_orders_count()

        assert new_count > old_count

    @allure.title("Увеличение счётчика заказов за сегодня")
    @allure.description("Создаём заказ и проверяем увеличение количества заказов за сегодня.")
    def test_today_orders_count_increases(self, driver, login_user):

        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_orders_feed()

        old_count = order_feed_page.get_today_orders_count()

        main_page.click_constructor()

        create_order(driver)

        main_page.click_orders_feed()

        WebDriverWait(driver, 30).until(lambda driver: (order_feed_page.get_today_orders_count() > old_count))

        new_count = order_feed_page.get_today_orders_count()

        assert new_count > old_count

    @allure.title("Номер нового заказа отображается в разделе «В работе»")
    @allure.description("Создаём заказ и проверяем появление его номера в разделе «В работе».")
    def test_new_order_appears_in_progress(self, driver, login_user):

        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_constructor()

        order_number = create_order(driver)

        main_page.click_orders_feed()

        WebDriverWait(driver, 30).until(lambda driver: any(order_number in order for order in order_feed_page.get_orders_in_progress()))

        orders = order_feed_page.get_orders_in_progress()

        assert any(order_number in order for order in orders), "Номер нового заказа не появился в разделе «В работе»"