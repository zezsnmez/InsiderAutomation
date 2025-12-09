# pages/careers_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage
from .qa_jobs_page import QaJobsPage

class CareersPage(BasePage):
    def is_opened(self) -> bool:
        return "careers" in self.driver.current_url

    QA_CARD = (By.XPATH, "//a[contains(@href, 'quality-assurance') or contains(., 'Quality Assurance')]")

    def click_qa_card(self) -> QaJobsPage:
        """
        Careers sayfasında QA kartına tıklar ve QA jobs sayfasına gider.
        """
        self.click(self.QA_CARD)
        return QaJobsPage(self.driver)
