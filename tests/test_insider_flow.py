import os
import time
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pages.home_page import HomePage
from pages.careers_page import CareersPage
from pages.qa_jobs_page import QaJobsPage


def test_insider_flow(driver):
    """
    Insider QA Job akışını uçtan uca test eden senaryo:
    1) Ana sayfayı aç
    2) Company → Careers
    3) QA kartına tıkla
    4) See all QA jobs
    5) Location + Department filtrele
    6) Job listesinde pozisyon, departman, lokasyon kontrol et
    7) View Role → Lever sayfasına yönlendirildiğini doğrula
    """

    # 1) Insider ana sayfası
    home = HomePage(driver)
    home.open_home()
    assert home.is_home_opened(), "Ana sayfa açılmadı!"

    # 2) Company → Careers
    careers = home.go_to_careers()
    time.sleep(2)  # dropdown animasyonu için kısa bekleme
    assert careers.is_opened(), "Careers sayfası açılmadı!"

    # 3) Careers → QA Card
    qa_page = careers.click_qa_card()
    time.sleep(2)

    # 4) See all QA jobs
    qa_page.click_see_all_qa_jobs()
    time.sleep(2)

    # 5) Filtreleme
    LOCATION = "Istanbul, Turkey"
    DEPARTMENT = "Quality Assurance"

    qa_page.apply_filters(LOCATION, DEPARTMENT)
    time.sleep(2)

    # 6) Job listesi al
    jobs = qa_page.get_all_jobs()
    assert len(jobs) > 0, "Filtre sonrası hiç iş bulunamadı!"

    # Her iş kartını doğrula
    for idx, job in enumerate(jobs):
        assert "Quality Assurance" in job["position"], f"#{idx} pozisyon yanlış → {job['position']}"
        assert "Quality Assurance" in job["department"], f"#{idx} departman yanlış → {job['department']}"
        assert "Istanbul" in job["location"] or "İstanbul" in job["location"], f"#{idx} lokasyon yanlış → {job['location']}"

    # 7) İlk job → View Role
    lever_page = qa_page.click_first_view_role()
    time.sleep(2)

    assert lever_page.is_opened(), "Lever başvuru sayfası açılmadı!"
