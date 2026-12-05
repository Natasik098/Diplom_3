from selenium.webdriver.common.by import By

#Навигация
CONSTRUCTOR_LINK = (By.XPATH, "//a[@href= '/']")

ORDERS_FEED_LINK = (By.XPATH, "//a[@href= '/feed']")

#Ингредиенты
INGREDIENT_IMAGE = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']")

BUN_CARD = (By.XPATH, "//a[.//img[@alt='Флюоресцентная булка R2-D3']]")

BUN_COUNTER = (By.XPATH, "//a[.//img[@alt='Флюоресцентная булка R2-D3']]" "//div[contains(@class, 'counter_counter')]")

#Модальное окно ингредиента
INGREDIENT_MODAL_TITLE = (By.XPATH, "//h2[contains(text(), 'Детали ингредиента')]")

CLOSE_MODAL_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

#Конструктор
CONSTRUCTOR_BASKET = (By.XPATH, "//div[contains(@class, 'BurgerConstructor_basket__container')]")

PLACE_ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ']")

#оформления заказа
ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'digits-large')]")

ORDER_SUCCESS_TEXT = (By.XPATH, "//p[contains(text(), 'Ваш заказ начали готовить')]")

#Лента заказов
TOTAL_ORDERS_COUNTER = (By.XPATH, "//div[p[contains(normalize-space(), " "'Выполнено за все время')]]/p[contains(@class, 'OrderFeed_number')]")

TODAY_ORDERS_COUNTER = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня:')]/following-sibling::p")

ORDERS_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderList__') " "and not(contains(@class, 'OrderFeed_orderListReady__'))]/li")

MODAL_OVERLAY = (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr")

ORDERS_READY = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__')]/li")