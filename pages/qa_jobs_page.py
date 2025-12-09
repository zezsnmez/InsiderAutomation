# pages/qa_jobs_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage

class QaJobsPage(BasePage):
    SEE_ALL_QA_JOBS_BUTTON = (By.XPATH, "//a[contains(., 'See all QA jobs') or contains(., 'See all QA')]")

    LOCATION_DROPDOWN = (By.XPATH, "//*[contains(., 'Location') and (self::label or self::span or self::div)]/following::div[1]")
    DEPARTMENT_DROPDOWN = (By.XPATH, "//*[contains(., 'Department') and (self::label or self::span or self::div)]/following::div[1]")

    JOB_CARD = (By.CSS_SELECTOR, "[class*='position-list-item'], [class*='job-item'], [class*='open-position'], [class*='position-card']")

    JOB_POSITION_IN_CARD = (By.CSS_SELECTOR, "[class*='position-title'], [data-position], [class*='job-title']")
    JOB_DEPARTMENT_IN_CARD = (By.CSS_SELECTOR, "[class*='position-department'], [data-department]")
    JOB_LOCATION_IN_CARD = (By.CSS_SELECTOR, "[class*='position-location'], [data-location], [class*='job-location']")

    VIEW_ROLE_BUTTON_IN_CARD = (By.XPATH, ".//a[contains(., 'View Role') or contains(., 'View role')]")

    def click_see_all_qa_jobs(self):
        self.click(self.SEE_ALL_QA_JOBS_BUTTON)

    def _select_option_from_dropdown(self, dropdown_locator, option_text: str):
        """
        Bazı sitelerde <select> değil custom dropdown kullanılır.
        O yüzden generic bir yaklaşım: önce dropdown'a tıkla,
        sonra açılan listeden text'e göre tıkla.
        """
        self.click(dropdown_locator)

        option_locator = (By.XPATH, f"//div[contains(@class, 'select') or contains(@class, 'dropdown') or contains(@class, 'menu')]//*[contains(text(), '{option_text}')]")
        self.click(option_locator)

    def apply_filters(self, location_text: str, department_text: str):
        """Location ve Department filtrelerini uygular."""
        self._select_option_from_dropdown(self.LOCATION_DROPDOWN, location_text)
        self._select_option_from_dropdown(self.DEPARTMENT_DROPDOWN, department_text)

    def get_job_cards(self):
        """Tüm job kartlarını döner."""
        return self.find_all(self.JOB_CARD)

    def _parse_job_card(self, card_element):
        """Tek bir job kartından position, department, location bilgilerini toplar."""
        def safe_get_text(by_locator):
            try:
                return card_element.find_element(*by_locator).text
            except Exception:
                return ""

        position = safe_get_text(self.JOB_POSITION_IN_CARD)
        department = safe_get_text(self.JOB_DEPARTMENT_IN_CARD)
        location = safe_get_text(self.JOB_LOCATION_IN_CARD)

        return {
            "position": position,
            "department": department,
            "location": location
        }

    def get_all_jobs(self):
        """Tüm kartları parse edip job listesi döner."""
        cards = self.get_job_cards()
        return [self._parse_job_card(card) for card in cards]

    def click_first_view_role(self):
        """İlk job kartındaki 'View Role' butonuna tıklar."""
        cards = self.get_job_cards()
        if not cards:
            raise AssertionError("Hiç iş kartı bulunamadı.")

        first_card = cards[0]
        button = first_card.find_element(*self.VIEW_ROLE_BUTTON_IN_CARD)
        button.click()
        return (self.driver)
