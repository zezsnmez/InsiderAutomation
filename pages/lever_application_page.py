# pages/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        """Verilen URL'i açar."""
        self.driver.get(url)

    def click(self, locator):
        """Locator ile verilen element tıklanabilir olana kadar bekler ve tıklar."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return element

    def find(self, locator):
        """Tek bir elementin DOM'da var olmasını bekler ve döner."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        """Birden fazla elementi bekler ve liste olarak döner."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def get_text(self, locator) -> str:
        """Elementin text'ini döner."""
        return self.find(locator).text

    def current_url_contains(self, text: str) -> bool:
        """Şu anki URL belirtilen metni içeriyor mu?"""
        return text in self.driver.current_url
