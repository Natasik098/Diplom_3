import allure

from pages.base_page import BasePage
from locators import (
    CONSTRUCTOR_LINK,
    ORDERS_FEED_LINK,
    MODAL_OVERLAY
)

class Header(BasePage):

    @allure.step("Нажать на кнопку «Конструктор»")
    def click_on_constructor_button(self):
        self.wait_invisibility(MODAL_OVERLAY)
        self.click_element(CONSTRUCTOR_LINK)

    @allure.step("Нажать на кнопку «Лента заказов»")
    def click_on_feed_button(self):
        self.wait_invisibility(MODAL_OVERLAY)
        self.click_element(ORDERS_FEED_LINK)