from locators import CONSTRUCTOR_LINK, ORDERS_FEED_LINK

class MainPage:

    def __init__(self, driver):
        self.driver = driver

    def click_constructor(self):
        self.driver.find_element(*CONSTRUCTOR_LINK).click()

    def click_orders_feed(self):
        self.driver.find_element(*ORDERS_FEED_LINK).click()