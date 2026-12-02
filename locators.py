from selenium.webdriver.common.by import By

CONSTRUCTOR_LINK = (By.XPATH, "//a[.//p[normalize-space()='Конструктор']]")
ORDERS_FEED_LINK = (By.XPATH, "//a[.//p[contains(normalize-space(), 'Лента')]]")