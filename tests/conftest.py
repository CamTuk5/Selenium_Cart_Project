import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from openpyxl import load_workbook
from pages.login_page import LoginPage

# Lưu kết quả từng test case
test_results = {}

@pytest.fixture
def logged_in_driver():
    options = Options()
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })
    options.add_argument("--disable-features=PasswordLeakDetection")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    try:
        driver.get("https://www.saucedemo.com/")
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        yield driver
    finally:
        driver.quit()

# Tự động bắt kết quả sau mỗi hàm test (test_TC_01 -> TC_01)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        # Lấy mã phía sau chữ "test_" (vd: test_TC_01 -> TC_01)
        tc_id = item.name.replace("test_", "").upper()
        test_results[tc_id] = "Passed" if rep.passed else "Failed"

# Tự động xuất file Excel mới và điền vào cột H (Status) khi chạy xong
def pytest_sessionfinish(session, exitstatus):
    input_excel = "docs/Test_Cases_QuanLyGioHang.xlsx"
    output_excel = "docs/Ket_Qua_Test_Cart.xlsx"

    if os.path.exists(input_excel) and test_results:
        wb = load_workbook(input_excel)
        ws = wb.active

        # Duyệt từ dòng 2 đến dòng 13 (tương ứng TC_01 đến TC_12)
        for row in range(2, ws.max_row + 1):
            # Cột A (cột 1) chứa mã TC_01, TC_02...
            cell_id = str(ws.cell(row=row, column=1).value or "").strip().upper()
            # Hỗ trợ khớp cả trường hợp Excel ghi TC_01 hoặc TC_CART_01
            short_id = cell_id.replace("TC_CART_", "TC_")

            if cell_id in test_results:
                ws.cell(row=row, column=8).value = test_results[cell_id]      # Cột H: Status
                ws.cell(row=row, column=9).value = "CamTu (Automation)"    # Cột I: Tester
            elif short_id in test_results:
                ws.cell(row=row, column=8).value = test_results[short_id]
                ws.cell(row=row, column=9).value = "CamTu (Automation)"

        wb.save(output_excel)