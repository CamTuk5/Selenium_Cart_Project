import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from openpyxl import load_workbook
from pages.login_page import LoginPage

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


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        tc_id = item.name.split("[")[0].replace("test_", "").upper()
        if rep.passed:
            test_results[tc_id] = {"status": "Passed", "actual": None}
        else:
            raw_msg = (
                rep.longrepr.reprcrash.message
                if hasattr(rep, "longrepr") and hasattr(rep.longrepr, "reprcrash")
                else str(rep.longrepr)
            )
            clean_msg = raw_msg.split("Stacktrace:")[0].replace("Message:", "").strip()
            test_results[tc_id] = {
                "status": "Failed",
                "actual": f"Lỗi thực tế: {clean_msg}"
            }


def pytest_sessionfinish(session, exitstatus):
    input_excel = "docs/Test_Cases_QuanLyGioHang.xlsx"
    output_excel = "docs/Ket_Qua_Test_Cart.xlsx"

    if os.path.exists(input_excel) and test_results:
        wb = load_workbook(input_excel)
        ws = wb.active

        for row in range(2, ws.max_row + 1):
            cell_id = str(ws.cell(row=row, column=1).value or "").strip().upper()
            short_id = cell_id.replace("TC_CART_", "TC_")
            matched_key = (
                cell_id if cell_id in test_results
                else (short_id if short_id in test_results else None)
            )

            if matched_key:
                res = test_results[matched_key]
                expected_text = ws.cell(row=row, column=6).value

                ws.cell(row=row, column=7).value = (
                    expected_text if res["status"] == "Passed" else res["actual"]
                )
                ws.cell(row=row, column=8).value = res["status"]
                ws.cell(row=row, column=9).value = "Nhóm 8 (Automation)"

        wb.save(output_excel)