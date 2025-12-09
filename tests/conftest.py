import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    """
    Her testten önce otomatik olarak Chrome driver'ı başlatır,
    test bitince kapatır.
    """
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    # ChromeDriver otomatik indiriliyor ve setup ediliyor
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.implicitly_wait(5)  # her element için 5 saniyelik genel bekleme
    yield driver

    # test bittikten sonra tarayıcı kapanır
    driver.quit()
