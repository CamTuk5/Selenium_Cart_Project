from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


# ==================================================
# TC_01: Thêm 1 sản phẩm từ trang danh sách
# ==================================================
def test_TC_01(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    product = "Sauce Labs Bolt T-Shirt"

    # Precondition
    assert "inventory.html" in logged_in_driver.current_url
    assert inventory.get_cart_count() == 0

    # Test Steps
    inventory.add_product(product)

    # Expected Result
    assert inventory.get_product_button_text(product) == "Remove"
    assert inventory.get_cart_count() == 1


# ==================================================
# TC_02: Thêm nhiều sản phẩm cùng lúc vào giỏ hàng
# ==================================================
def test_TC_02(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Onesie"
    ]

    # Precondition
    assert "inventory.html" in logged_in_driver.current_url
    assert inventory.get_cart_count() == 0

    # Test Steps
    for product in products:
        inventory.add_product(product)

    # Expected Result
    for product in products:
        assert inventory.get_product_button_text(product) == "Remove"

    assert inventory.get_cart_count() == 3


# ==================================================
# TC_03: Thêm sản phẩm từ trang chi tiết sản phẩm
# ==================================================
def test_TC_03(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    product = "Sauce Labs Fleece Jacket"

    # Precondition
    assert "inventory.html" in logged_in_driver.current_url
    assert inventory.get_cart_count() == 0

    # Test Steps
    inventory.open_product_detail(product)

    assert "inventory-item.html" in logged_in_driver.current_url

    inventory.add_product_from_detail()

    # Expected Result
    assert inventory.get_detail_button_text() == "Remove"
    assert inventory.get_cart_count() == 1


# ==================================================
# TC_04: Xem giỏ hàng khi chưa thêm sản phẩm nào
# ==================================================
def test_TC_04(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    # Precondition
    assert inventory.get_cart_count() == 0

    # Test Steps
    inventory.open_cart()

    # Expected Result
    assert "cart.html" in logged_in_driver.current_url
    assert cart.is_empty()
    assert cart.is_continue_shopping_visible()
    assert cart.is_checkout_visible()


# ==================================================
# TC_05: Kiểm tra thông tin sản phẩm trong giỏ hàng
# ==================================================
def test_TC_05(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)
    login_page = LoginPage(logged_in_driver)

    product = "Sauce Labs Backpack"

    # Precondition
    expected_price = "$29.99"
    expected_description = inventory.get_product_description(product)

    inventory.add_product(product)

    # Đăng xuất để chuẩn bị đăng nhập lại
    inventory.logout()

    # Test Steps
    # Bước 1: Đăng nhập lại
    login_page.login("standard_user", "secret_sauce")

    # Bước 2: Mở giỏ hàng
    inventory.open_cart()

    # Bước 3: Lấy thông tin sản phẩm
    info = cart.get_product_info(product)

    # Expected Result
    assert "cart.html" in logged_in_driver.current_url
    assert info["name"] == product
    assert info["price"] == expected_price
    assert info["description"] == expected_description
    assert cart.is_continue_shopping_visible()
    assert cart.is_checkout_visible()


# ==================================================
# TC_06: Kiểm tra số lượng mặc định trong giỏ hàng
# ==================================================
def test_TC_06(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    products = [
        "Test.allTheThings() T-Shirt (Red)",
        "Sauce Labs Bolt T-Shirt"
    ]

    # Precondition: Thêm 2 sản phẩm khác nhau
    for product in products:
        inventory.add_product(product)

    # Test Steps
    # Bước 1: Mở giỏ hàng
    inventory.open_cart()

    # Kiểm tra có đủ 2 sản phẩm
    assert cart.get_item_count() == 2

    # Bước 2: Kiểm tra số lượng từng sản phẩm
    for product in products:
        info = cart.get_product_info(product)

        # Expected Result
        assert info["quantity"] == 1, (
            f"Số lượng mặc định của {product} không bằng 1"
        )