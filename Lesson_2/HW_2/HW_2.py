from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.common.by import By
from time import sleep
import pytest
from webdriver_manager.firefox import GeckoDriverManager

@pytest.fixture
def driver():
    # Настройка драйвера Firefox через WebDriverManager
    service = FirefoxService(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service)
    yield driver  # Запуск браузера
    driver.quit()

def test_payment_section(driver):
    # 1. Открыть сайт
    driver.get("https://itcareerhub.de/ru")
    sleep(3)

    # 2. Перейти в раздел "Способы оплаты"
    payment_link = driver.find_element(By.LINK_TEXT, "Способы оплаты")
    payment_link.click()
    sleep(3)

    # 3. Сделать скриншот секции (или всей страницы)
    driver.save_screenshot("./payment_section.png")

    print("✅ Скриншот сохранён как payment_section.png")