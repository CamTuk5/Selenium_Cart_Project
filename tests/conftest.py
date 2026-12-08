import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from openpyxl import load_workbook
from pages.login_page import LoginPage

# Lưu kết quả từng test case: {"TC_01": {"status": "Passed", "actual": "..."}}
test_results = {}


def _create_chrome_driver():
    options = Options()
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })
    options.add_argument("--disable-features=PasswordLeakDetection")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver


@pytest.fixture
def logged_in_driver():
    driver = _create_chrome_driver()
    try:
        driver.get("https://www.saucedemo.com/")
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def problem_user_driver():
    driver = _create_chrome_driver()
    try:
        driver.get("https://www.saucedemo.com/")
        login_page = LoginPage(driver)
        login_page.login("problem_user", "secret_sauce")
        yield driver
    finally:
        driver.quit()


# Tự động bắt kết quả & lý do lỗi sau mỗi hàm test (test_TC_01 -> TC_01)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        tc_id = item.name.replace("test_", "").upper()
        if rep.passed:
            test_results[tc_id] = {
                "status": "Passed",
                "actual": "Hệ thống hoạt động đúng như kết quả mong đợi."
            }
        else:
            if hasattr(rep, "longrepr") and hasattr(rep.longrepr, "reprcrash"):
                err_msg = rep.longrepr.reprcrash.message
            else:
                err_msg = str(rep.longrepr)
            test_results[tc_id] = {
                "status": "Failed",
                "actual": f"Lỗi thực tế: {err_msg}"
            }


# Tự động xuất file Excel mới và điền vào cột G (Actual Result), H (Status), I (Tester)
def pytest_sessionfinish(session, exitstatus):
    input_excel = "docs/Test_Cases_QuanLyGioHang.xlsx"
    output_excel = "docs/Ket_Qua_Test_Cart.xlsx"

    if os.path.exists(input_excel) and test_results:
        wb = load_workbook(input_excel)
        ws = wb.active

        for row in range(2, ws.max_row + 1):
            cell_id = str(ws.cell(row=row, column=1).value or "").strip().upper()
            short_id = cell_id.replace("TC_CART_", "TC_")

            matched_key = None
            if cell_id in test_results:
                matched_key = cell_id
            elif short_id in test_results:
                matched_key = short_id

            if matched_key:
                res = test_results[matched_key]
                # Ghi đè cột G (Actual Result) khi test Failed để hiển thị rõ bug hệ thống
                if res["status"] == "Failed":
                    ws.cell(row=row, column=7).value = res["actual"]
                ws.cell(row=row, column=8).value = res["status"]          # Cột H: Status
                ws.cell(row=row, column=9).value = "Team 5 (Automation)"  # Cột I: Tester

        wb.save(output_excel)