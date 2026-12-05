import allure

from pages.base_page import BasePage
from locators import (
    TOTAL_ORDERS_COUNTER,
    TODAY_ORDERS_COUNTER,
    ORDERS_IN_PROGRESS,
    ORDERS_READY
)

class OrderFeedPage(BasePage):

    @allure.step("Получить количество заказов за всё время")
    def get_total_orders_count(self):
        return int(self.get_text(TOTAL_ORDERS_COUNTER))

    @allure.step("Получить количество заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(TODAY_ORDERS_COUNTER))

    @allure.step("Получить список заказов в разделе «В работе»")
    def get_orders_in_progress(self):
        orders = self.find_elements(ORDERS_IN_PROGRESS)
        return [order.text for order in orders]

    @allure.step("Дождаться общего количества заказов")
    def wait_for_total_orders_count_increase(self, old_count):
        self.wait.until(lambda driver: self.get_total_orders_count() > old_count)

    @allure.step("Дождаться увеличения количества заказов за сегодня")
    def wait_for_today_orders_count_increase(self, old_count):
        self.wait.until(lambda driver: self.get_today_orders_count() > old_count)

    @allure.step("Дождаться появления заказа в разделе «В работе»")
    def wait_for_order_in_progress(self, order_number):
       formatted_order_number = str(order_number).zfill(5)

       self.wait.until(
           lambda driver: any(
                formatted_order_number in order
                for order in self.get_orders_in_progress()
            )
        )
    @allure.step("Получить список заказов в разделе 'Готовы'")
    def get_orders_ready(self):
        orders = self.find_elements(ORDERS_READY)
        return [order.text for order in orders]