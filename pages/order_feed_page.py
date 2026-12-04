import allure

from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

from locators import (
    TOTAL_ORDERS_COUNTER,
    TODAY_ORDERS_COUNTER,
    ORDERS_IN_PROGRESS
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
        self.wait.until(
            EC.presence_of_element_located(ORDERS_IN_PROGRESS)
        )

        orders = self.driver.find_elements(*ORDERS_IN_PROGRESS)

        return [order.text for order in orders]