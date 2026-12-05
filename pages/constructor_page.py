import allure

from pages.base_page import BasePage
from locators import (
    CONSTRUCTOR_LINK,
    ORDERS_FEED_LINK,
    INGREDIENT_IMAGE,
    INGREDIENT_MODAL_TITLE,
    CLOSE_MODAL_BUTTON,
    BUN_CARD,
    BUN_COUNTER,
    CONSTRUCTOR_BASKET,
    PLACE_ORDER_BUTTON,
    ORDER_NUMBER,
    ORDER_SUCCESS_TEXT
)

class ConstructorPage(BasePage):

    @allure.step("Перейти в конструктор")
    def click_constructor(self):
        self.click_element(CONSTRUCTOR_LINK)

    @allure.step("Перейти в ленту заказов")
    def click_orders_feed(self):
        self.click_element(ORDERS_FEED_LINK)

    @allure.step("Открыть карточку ингредиента")
    def click_ingredient(self):
        self.click_element(INGREDIENT_IMAGE)

    @allure.step("Получить заголовок модального окна ингредиента")
    def get_modal_title(self):
        return self.get_text(INGREDIENT_MODAL_TITLE)
    
    @allure.step("Проверить отображение окна ингредиента")
    def is_ingredient_modal_displayed(self):
        return self.check_displaying(INGREDIENT_MODAL_TITLE)

    @allure.step("Дождаться закрытия окна ингредиента")
    def wait_ingredient_modal_closed(self):
        return self.wait_invisibility(INGREDIENT_MODAL_TITLE)

    @allure.step("Закрыть модальное окно ингредиента")
    def close_modal(self):
        self.click_element(CLOSE_MODAL_BUTTON)

    @allure.step("Получить количество булок в конструкторе")
    def get_bun_counter_value(self):
        elements = self.find_elements(BUN_COUNTER)

        if not elements:
            return 0

        return int(elements[0].text)

    @allure.step("Добавить булку в конструктор")
    def add_ingredient_to_basket(self):
        self.drag_and_drop_by_js(
            BUN_CARD,
            CONSTRUCTOR_BASKET
        )

    @allure.step("Оформить заказ")
    def click_on_order_place_button(self):
        self.click_element(PLACE_ORDER_BUTTON)

    @allure.step("Получить номер созданного заказа")
    def get_order_number(self):
        self.wait_for_text_change(ORDER_NUMBER, "9999")
        return self.get_text(ORDER_NUMBER).strip()

    @allure.step("Дождаться сообщения об успешном оформлении заказа")
    def wait_order_success(self):
        self.wait_for_any_visible_element(ORDER_SUCCESS_TEXT)

    @allure.step("Закрыть окно с результатом оформления заказа")
    def close_order_modal(self):
        self.close_modal()
        self.wait_invisibility(ORDER_SUCCESS_TEXT)

    @allure.step("Создать новый заказ")
    def create_order(self):
        self.add_ingredient_to_basket()
        self.click_on_order_place_button()
        self.wait_order_success()

        order_number = self.get_order_number()
        self.close_order_modal()

        return order_number