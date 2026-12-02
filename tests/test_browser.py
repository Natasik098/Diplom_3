from locators import CONSTRUCTOR_LINK, ORDERS_FEED_LINK

def test_open_stellar_burgers(driver):
    constructor = driver.find_element(*CONSTRUCTOR_LINK)

    assert constructor.is_displayed()
    assert constructor.text == "Конструктор"

def test_open_orders_feed(driver):
    orders_feed = driver. find_element(*ORDERS_FEED_LINK)
    orders_feed.click()

    assert "/feed" in driver.current_url
    assert "Лента заказов" in driver.title or driver.find_element(*ORDERS_FEED_LINK).is_displayed()

def test_open_constructor_from_feed(driver):
    driver.find_element(*ORDERS_FEED_LINK).click()
    driver.find_element(*CONSTRUCTOR_LINK).click()

    assert driver.current_url.endswith("/")