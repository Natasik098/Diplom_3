import allure

from pages.base_page import BasePage
from locators import CONSTRUCTOR_LINK, ORDERS_FEED_LINK
from contains import BASE_URL, FEED_URL

class MainPage(BasePage):

    @allure.step("Перейти в конструктор")
    def click_constructor(self):
        self.click_element(CONSTRUCTOR_LINK)
        self.wait.until(lambda driver: driver.current_url == f"{BASE_URL}/")

    @allure.step("Перейти в ленту заказов")
    def click_orders_feed(self):
        self.click_element(ORDERS_FEED_LINK)
        self.wait.until(lambda driver: driver.current_url == FEED_URL)