
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    CART_ITEM = (By.CLASS_NAME, "cart_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_DESC = (By.CLASS_NAME, "inventory_item_desc")
    PRODUCT_QUANTITY = (By.CLASS_NAME, "cart_quantity")

    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_items(self):
        self.wait.until(
            EC.url_contains("cart.html")
        )

        return self.driver.find_elements(
            *self.CART_ITEM
        )

    def get_item_count(self):
        return len(self.get_items())

    def is_empty(self):
        return self.get_item_count() == 0

    def get_product_names(self):
        return [
            item.find_element(*self.PRODUCT_NAME).text
            for item in self.get_items()
        ]

    def get_product_info(self, product_name):
        for item in self.get_items():
            name = item.find_element(
                *self.PRODUCT_NAME
            ).text

            if name == product_name:
                return {
                    "name": name,
                    "price": item.find_element(
                        *self.PRODUCT_PRICE
                    ).text,
                    "description": item.find_element(
                        *self.PRODUCT_DESC
                    ).text,
                    "quantity": int(
                        item.find_element(
                            *self.PRODUCT_QUANTITY
                        ).text
                    )
                }

        raise ValueError(
            f"Không tìm thấy sản phẩm: {product_name}"
        )

    def is_continue_shopping_visible(self):
        return self.driver.find_element(
            *self.CONTINUE_SHOPPING
        ).is_displayed()

    def is_checkout_visible(self):
        return self.driver.find_element(
            *self.CHECKOUT_BUTTON
        ).is_displayed()

    def remove_product(self, product_name):
        for item in self.get_items():
            name = item.find_element(
                *self.PRODUCT_NAME
            ).text

            if name == product_name:
                item.find_element(
                    By.TAG_NAME, "button"
                ).click()
                return

        raise ValueError(
            f"Không tìm thấy sản phẩm: {product_name}"
        )

    def get_cart_count(self):
        badges = self.driver.find_elements(
            *self.CART_BADGE
        )

        if not badges:
            return 0

        return int(badges[0].text)

    def continue_shopping(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.CONTINUE_SHOPPING
            )
        ).click()

        self.wait.until(
            EC.url_contains("inventory.html")
        )

    def checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.CHECKOUT_BUTTON
            )
        ).click()

        self.wait.until(
            EC.url_contains("checkout-step-one.html")
        )
