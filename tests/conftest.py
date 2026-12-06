import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage


@pytest.fixture
def logged_in_driver():

    # 1. Cấu hình Chrome
    options = Options()

    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })

    options.add_argument(
        "--disable-features=PasswordLeakDetection"
    )

    # 2. Mở trình duyệt Chrome và vào SauceDemo
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    try:
        driver.get("https://www.saucedemo.com/")

        # 3. Tự động đăng nhập (Precondition)
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")

        # 4. Giao trình duyệt cho TV3 và TV4 chạy test
        yield driver

    finally:
        # 5. Tự động đóng Chrome sau khi chạy test
        driver.quit()