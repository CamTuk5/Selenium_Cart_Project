from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


# ==========================================================
# TC_07: Xóa sản phẩm ngay tại trang danh sách sản phẩm
# ==========================================================
def test_TC_07(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    product = "Sauce Labs Bolt T-Shirt"

    # Precondition
    assert "inventory.html" in logged_in_driver.current_url
    inventory.add_product(product)
    assert inventory.get_cart_count() == 1

    # Test Steps
    inventory.remove_product(product)

    # Expected Result
    assert inventory.get_product_button_text(product) == "Add to cart"
    assert inventory.get_cart_count() == 0


# ==========================================================
# TC_08: Xóa sản phẩm bên trong trang giỏ hàng
# ==========================================================
def test_TC_08(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)
    product = "Sauce Labs Bike Light"

    # Precondition 
    inventory.add_product(product)
    inventory.open_cart()
    assert "cart.html" in logged_in_driver.current_url
    assert product in cart.get_product_names()

    # Test Steps
    cart.remove_product(product)

    # Expected Result
    assert product not in cart.get_product_names()
    assert cart.is_empty()
    assert cart.get_cart_count() == 0


# ==========================================================
# TC_09: Điều hướng quay lại mua sắm bằng nút Continue Shopping
# ==========================================================
def test_TC_09(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    # Precondition
    inventory.open_cart()
    assert "cart.html" in logged_in_driver.current_url

    # Test Steps
    cart.continue_shopping()

    # Expected Result
    assert "inventory.html" in logged_in_driver.current_url


# ==========================================================
# TC_10: Chuyển sang bước thanh toán bằng nút Checkout
# ==========================================================
def test_TC_10(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)
    product = "Sauce Labs Backpack"

    # Precondition
    inventory.add_product(product)
    inventory.open_cart()
    assert "cart.html" in logged_in_driver.current_url

    # Test Steps
    cart.checkout()

    # Expected Result
    assert "checkout-step-one.html" in logged_in_driver.current_url


# ==========================================================
# TC_11: Kiểm tra giữ trạng thái giỏ hàng khi tải lại trang (F5)
# ==========================================================
def test_TC_11(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)
    product = "Sauce Labs Bolt T-Shirt"

    # Precondition
    inventory.add_product(product)
    assert inventory.get_cart_count() == 1

    # Test Steps
    logged_in_driver.refresh()
    assert inventory.get_cart_count() == 1

    inventory.open_cart()

    # Expected Result
    assert product in cart.get_product_names()
    assert cart.get_cart_count() == 1


# ==========================================================
# TC_12: Kiểm tra trạng thái giỏ hàng sau khi Logout và Login lại
# ==========================================================
def test_TC_12(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    login_page = LoginPage(logged_in_driver)
    cart = CartPage(logged_in_driver)
    product = "Sauce Labs Backpack"

    # Precondition
    inventory.add_product(product)
    assert inventory.get_cart_count() == 1

    # Test Steps
    inventory.logout()
    login_page.login("standard_user", "secret_sauce")

    # Expected Result
    assert inventory.get_cart_count() == 1
    inventory.open_cart()
    assert product in cart.get_product_names()