from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException


class InventoryPage:

    # ==================== LOCATORS ====================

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

    # ==================== KHỞI TẠO ====================

    def __init__(self, driver):
        self.driver = driver

        self.wait = WebDriverWait(
            driver,
            10,
            ignored_exceptions=(
                StaleElementReferenceException,
            )
        )

    # ==================== CLICK ELEMENT ====================

    def click_element(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

        self.wait.until(
            EC.element_to_be_clickable(element)
        ).click()

    # ==================== TÌM SẢN PHẨM ====================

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

    # ==================== THÊM SẢN PHẨM ====================

    def add_product(self, product_name):
        old_count = self.get_cart_count()

        product = self.get_product(product_name)

        button = product.find_element(
            By.CSS_SELECTOR,
            "button[id^='add-to-cart']"
        )

        self.click_element(button)

        self.wait.until(
            lambda driver:
            self.get_product_button_text(product_name) == "Remove",
            message=f"Không thêm được sản phẩm: {product_name}"
        )

        self.wait.until(
            lambda driver:
            self.get_cart_count() == old_count + 1,
            message="Số lượng giỏ hàng không tăng"
        )

    # ==================== XÓA SẢN PHẨM ====================

    def remove_product(self, product_name):
        old_count = self.get_cart_count()

        product = self.get_product(product_name)

        button = product.find_element(
            By.CSS_SELECTOR,
            "button[id^='remove']"
        )

        self.click_element(button)

        self.wait.until(
            lambda driver:
            self.get_product_button_text(product_name) == "Add to cart",
            message=f"Không xóa được sản phẩm: {product_name}"
        )

        self.wait.until(
            lambda driver:
            self.get_cart_count() == old_count - 1,
            message="Số lượng giỏ hàng không giảm"
        )

    # ==================== TRẠNG THÁI NÚT ====================

    def get_product_button_text(self, product_name):
        product = self.get_product(product_name)

        return product.find_element(
            By.TAG_NAME,
            "button"
        ).text

    # ==================== LẤY GIÁ SẢN PHẨM ====================

    def get_product_price(self, product_name):
        product = self.get_product(product_name)

        return product.find_element(
            *self.PRODUCT_PRICE
        ).text

    # ==================== LẤY MÔ TẢ ====================

    def get_product_description(self, product_name):
        product = self.get_product(product_name)

        return product.find_element(
            *self.PRODUCT_DESC
        ).text

    # ==================== SỐ LƯỢNG GIỎ HÀNG ====================

    def get_cart_count(self):
        badges = self.driver.find_elements(
            *self.CART_BADGE
        )

        if not badges:
            return 0

        return int(badges[0].text)

    # ==================== MỞ GIỎ HÀNG ====================

    def open_cart(self):
        self.driver.execute_script(
            "window.scrollTo(0, 0);"
        )

        cart_button = self.wait.until(
            EC.element_to_be_clickable(
                self.CART_LINK
            )
        )

        self.click_element(cart_button)

        self.wait.until(
            EC.url_contains("cart.html"),
            message="Không chuyển được sang trang Cart"
        )

        self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "cart_list")
            )
        )

    # ==================== MỞ CHI TIẾT SẢN PHẨM ====================

    def open_product_detail(self, product_name):
        product = self.get_product(product_name)

        product_link = product.find_element(
            *self.PRODUCT_NAME
        )

        self.click_element(product_link)

        self.wait.until(
            EC.url_contains("inventory-item.html"),
            message="Không mở được trang chi tiết sản phẩm"
        )

    # ==================== THÊM TỪ TRANG CHI TIẾT ====================

    def add_product_from_detail(self):
        old_count = self.get_cart_count()

        button = self.wait.until(
            EC.element_to_be_clickable(
                self.DETAIL_ADD
            )
        )

        self.click_element(button)

        self.wait.until(
            EC.visibility_of_element_located(
                self.DETAIL_REMOVE
            ),
            message="Nút chưa chuyển thành Remove"
        )

        self.wait.until(
            lambda driver:
            self.get_cart_count() == old_count + 1,
            message="Số lượng giỏ hàng không tăng"
        )

    # ==================== TRẠNG THÁI NÚT CHI TIẾT ====================

    def get_detail_button_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.DETAIL_REMOVE
            )
        ).text

    # ==================== QUAY LẠI INVENTORY ====================

    def back_to_inventory(self):
        button = self.wait.until(
            EC.element_to_be_clickable(
                self.BACK_BUTTON
            )
        )

        self.click_element(button)

        self.wait.until(
            EC.url_contains("inventory.html")
        )

        self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "inventory_list")
            )
        )

    # ==================== ĐĂNG XUẤT ====================

    def logout(self):
        menu_button = self.wait.until(
            EC.element_to_be_clickable(
                self.MENU_BUTTON
            )
        )

        self.click_element(menu_button)

        logout_button = self.wait.until(
            EC.element_to_be_clickable(
                self.LOGOUT_LINK
            )
        )

        self.click_element(logout_button)

        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "login-button")
            )
        )