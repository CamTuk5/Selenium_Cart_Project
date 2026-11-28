import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage

@pytest.fixture
def logged_in_driver():
    # 1. Cấu hình tắt popup lưu mật khẩu của Chrome để không che nút bấm
    options = Options()
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    })
    
    # 2. Mở trình duyệt Chrome và vào trang SauceDemo
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    
    # 3. Tự động đăng nhập sẵn (Precondition)
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")
    
    # 4. Giao trình duyệt đã đăng nhập xong cho TV3 và TV4 chạy test
    yield driver
    
    # 5. Chạy xong test thì tự động tắt Chrome
    driver.quit()