# pages/home_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage
from .careers_page import CareersPage

class HomePage(BasePage):
    URL = "https://insiderone.com/"

    COMPANY_MENU = (By.ID, "navbarDropdownMenuLink")
    CAREERS_LINK = (By.XPATH, "//a[@class='dropdown-sub' and @href='https://useinsider.com/careers/']")

    def open_home(self):
        """Insider ana sayfasını açar."""
        self.open(self.URL)

    def is_home_opened(self) -> bool:
        """Ana sayfa gerçekten açılmış mı, basit bir URL kontrolü yapıyoruz."""
        return "useinsider.com" in self.driver.current_url

    def go_to_careers(self) -> CareersPage:
        """
        Üst menüden Company > Careers adımlarını takip eder.
        """
        self.click(self.COMPANY_MENU)
        self.click(self.CAREERS_LINK)
        return CareersPage(self.driver)

    def open_resources(self):
        """
        Üst menüdeki Resources butonuna tıklar.
        """
        self.click(self.RESOURCES_BUTTON)

    def go_to_case_studies(self):
        """
        Resources menüsü altından Case Studies linkine tıklar.
        """
        # Önce Resources menüsünü aç
        self.click(self.RESOURCES_BUTTON)

        # Sonra Case Studies'e tıkla
        self.click(self.CASE_STUDIES)


