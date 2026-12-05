import allure

from pages.main_page import MainPage
from pages.constructor_page import ConstructorPage
from pages.order_feed_page import OrderFeedPage

@allure.suite("Проверки ленты заказов")
class TestOrderCreation:

    @allure.title("Увеличение счётчика заказов за всё время")
    @allure.description("Создаём заказ и проверяем увеличение общего количества заказов.")
    def test_total_orders_count_increases(self, driver, login_user):
        main_page = MainPage(driver)
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_orders_feed()

        old_count = order_feed_page.get_total_orders_count()

        main_page.click_constructor()

        constructor_page.create_order()

        main_page.click_orders_feed()
        order_feed_page.wait_for_total_orders_count_increase(old_count)

        new_count = order_feed_page.get_total_orders_count()

        assert new_count > old_count, ("Общее количество заказов не увеличилось")

    @allure.title("Увеличение счётчика заказов за сегодня")
    @allure.description("Создаём заказ и проверяем увеличение количества заказов за сегодня.")
    def test_today_orders_count_increases(self, driver, login_user):
        main_page = MainPage(driver)
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_orders_feed()

        old_count = order_feed_page.get_today_orders_count()

        main_page.click_constructor()

        constructor_page.create_order()

        main_page.click_orders_feed()

        order_feed_page.wait_for_total_orders_count_increase(old_count)

        new_count = order_feed_page.get_today_orders_count()

        assert new_count > old_count, ("Количество заказов за сегодня не увеличилось")


    @allure.title("Номер нового заказа отображается в разделе «В работе»")
    @allure.description("Создаём заказ и проверяем появление его номера в разделе «В работе».")
    def test_new_order_appears_in_progress(self, driver, login_user):
        main_page = MainPage(driver)
        constructor_page = ConstructorPage(driver)
        order_feed_page = OrderFeedPage(driver)

        main_page.click_constructor()

        order_number = constructor_page.create_order()

        main_page.click_orders_feed()
        order_feed_page.wait_for_order_in_progress(order_number)
        orders = order_feed_page.get_orders_in_progress()
        formatted_order_number = str(order_number).zfill(5)

        assert any(
            formatted_order_number in order
            for order in orders
        ), ("Номер нового заказа не появился в разделе «В работе»")