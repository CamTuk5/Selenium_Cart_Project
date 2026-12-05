
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    PRODUCT_ITEM = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_DESC = (By.CLASS_NAME, "inventory_item_desc")

    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    DETAIL_ADD = (By.ID, "add-to-cart")
    DETAIL_REMOVE = (By.ID, "remove")
    BACK_BUTTON = (By.ID, "back-to-products")

    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_product(self, product_name):
        products = self.wait.until(
            EC.visibility_of_all_elements_located(
                self.PRODUCT_ITEM
            )
        )

        for product in products:
            name = product.find_element(
                *self.PRODUCT_NAME
            ).text

            if name == product_name:
                return product

        raise ValueError(
            f"Không tìm thấy sản phẩm: {product_name}"
        )

    def add_product(self, product_name):
        product = self.get_product(product_name)

        button = product.find_element(
            By.CSS_SELECTOR, "button[id^='add-to-cart']"
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            button
        )

        time.sleep(1)

        button.click()

        time.sleep(2)

        self.wait.until(
            lambda driver:
            self.get_product_button_text(product_name) == "Remove"
        )

    def remove_product(self, product_name):
        product = self.get_product(product_name)

        product.find_element(
            By.CSS_SELECTOR, "button[id^='remove']"
        ).click()

        time.sleep(2)

    def get_product_button_text(self, product_name):
        product = self.get_product(product_name)

        return product.find_element(
            By.TAG_NAME, "button"
        ).text

    def get_product_price(self, product_name):
        product = self.get_product(product_name)

        return product.find_element(
            *self.PRODUCT_PRICE
        ).text

    def get_product_description(self, product_name):
        product = self.get_product(product_name)

        return product.find_element(
            *self.PRODUCT_DESC
        ).text

    def get_cart_count(self):
        badges = self.driver.find_elements(
            *self.CART_BADGE
        )

        if not badges:
            return 0

        return int(badges[0].text)

    def open_cart(self):
        cart_button = self.wait.until(
            EC.element_to_be_clickable(self.CART_LINK)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            cart_button
        )

        time.sleep(1)

        cart_button.click()

        time.sleep(2)

        self.wait.until(
            EC.url_contains("cart.html")
        )

    def open_product_detail(self, product_name):
        product = self.get_product(product_name)

        product.find_element(
            *self.PRODUCT_NAME
        ).click()

        self.wait.until(
            EC.url_contains("inventory-item.html")
        )

        time.sleep(2)

    def add_product_from_detail(self):
        self.wait.until(
            EC.element_to_be_clickable(self.DETAIL_ADD)
        ).click()

        time.sleep(2)

    def get_detail_button_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.DETAIL_REMOVE
            )
        ).text

    def back_to_inventory(self):
        self.wait.until(
            EC.element_to_be_clickable(self.BACK_BUTTON)
        ).click()

        self.wait.until(
            EC.url_contains("inventory.html")
        )

        time.sleep(2)

    def logout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.MENU_BUTTON)
        ).click()

        time.sleep(2)

        self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT_LINK)
        ).click()

        time.sleep(2)

        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "login-button")
            )
        )
