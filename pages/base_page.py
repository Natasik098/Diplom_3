import allure

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @allure.step("Открыть страницу: {url}")
    def open_page(self, url):
        self.driver.get(url)

    @allure.step("Найти один элемент")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Найти несколько элементов")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Нажать на элемент")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Нажать на элемент через JavaScript")
    def click_element_js(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    @allure.step("Проверить отображение элемента")
    def check_displaying(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.is_displayed()

    @allure.step("Получить атрибут элемента")
    def get_attribute(self, locator, attribute):
        element = self.find_element(locator)
        return element.get_attribute(attribute)

    @allure.step("Получить URL страницы")
    def check_url(self):
        return self.driver.current_url

    @allure.step("Дождаться перехода на нужный URL")
    def wait_for_url(self, url):
        self.wait.until(lambda driver: driver.current_url == url)

    @allure.step("Дождаться исчезновения элемента")
    def wait_invisibility(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Перетащить элемент в другую область")
    def drag_and_drop_by_js(self, source_locator, target_locator):
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)

        self.driver.execute_script("""
            const source = arguments[0];
            const target = arguments[1];

            const dataTransfer = new DataTransfer();

            source.dispatchEvent(new DragEvent('dragstart', {
                bubbles: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('dragenter', {
                bubbles: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('dragover', {
                bubbles: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('drop', {
                bubbles: true,
                dataTransfer: dataTransfer
            }));

            source.dispatchEvent(new DragEvent('dragend', {
                bubbles: true,
                dataTransfer: dataTransfer
            }));
        """, source, target)

    @allure.step("Дождаться изменения текста элемента")
    def wait_for_text_change(self, locator, old_text):
        def text_changed(driver):
            element = driver.find_element(*locator)
            current_text = element.text.strip()

            if current_text and current_text != old_text: 
                return element
            
            return False
        
        return self.wait.until(text_changed)

    @allure.step("Дождаться отображения хотя бы одного элемента")
    def wait_for_any_visible_element(self, locator):
        return self.wait.until(EC.visibility_of_any_elements_located(locator))

    @allure.step("Получить идентификатор текущей вкладки")
    def get_current_window_handle(self):
        return self.driver.current_window_handle

    @allure.step("Открыть новую вкладку")
    def open_new_tab(self, url):
        self.driver.switch_to.new_window("tab")
        self.driver.get(url)

    @allure.step("Переключиться на вкладку")
    def switch_to_window(self, window_handle):
        self.driver.switch_to.window(window_handle)

    @allure.step("Обновить страницу")
    def refresh_page(self):
        self.driver.refresh()