
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


# TC_01: Thêm 1 sản phẩm từ trang danh sách
def test_TC_01(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    product = "Sauce Labs Bolt T-Shirt"

    assert inventory.get_cart_count() == 0

    inventory.add_product(product)

    assert inventory.get_product_button_text(product) == "Remove"
    assert inventory.get_cart_count() == 1


# TC_02: Thêm nhiều sản phẩm
def test_TC_02(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Onesie"
    ]

    assert inventory.get_cart_count() == 0

    for product in products:
        print(f"\nĐang thêm: {product}")

        inventory.add_product(product)

        assert inventory.get_product_button_text(product) == "Remove", \
            f"Không thêm được sản phẩm: {product}"

        print(f"Đã thêm: {product}")
        print(f"Số lượng giỏ: {inventory.get_cart_count()}")

    assert inventory.get_cart_count() == 3

# TC_03: Thêm sản phẩm từ trang chi tiết
def test_TC_03(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)

    product = "Sauce Labs Fleece Jacket"

    assert inventory.get_cart_count() == 0

    inventory.open_product_detail(product)
    inventory.add_product_from_detail()

    assert inventory.get_detail_button_text() == "Remove"
    assert inventory.get_cart_count() == 1


# TC_04: Xem giỏ hàng trống
def test_TC_04(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    assert inventory.get_cart_count() == 0

    inventory.open_cart()

    assert "cart.html" in logged_in_driver.current_url
    assert cart.is_empty()
    assert cart.is_continue_shopping_visible()
    assert cart.is_checkout_visible()


# TC_05: Kiểm tra thông tin sản phẩm
def test_TC_05(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)
    login = LoginPage(logged_in_driver)

    product = "Sauce Labs Backpack"

    expected_description = inventory.get_product_description(
        product
    )

    # Chuẩn bị sản phẩm trong giỏ
    inventory.add_product(product)

    # Đăng xuất và đăng nhập lại
    inventory.logout()
    login.login("standard_user", "secret_sauce")

    # Mở giỏ hàng
    inventory.open_cart()

    info = cart.get_product_info(product)

    assert "cart.html" in logged_in_driver.current_url
    assert info["name"] == product
    assert info["price"] == "$29.99"
    assert info["description"] == expected_description
    assert cart.is_continue_shopping_visible()
    assert cart.is_checkout_visible()


# TC_06: Kiểm tra số lượng mặc định
def test_TC_06(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    products = [
        "Test.allTheThings() T-Shirt (Red)",
        "Sauce Labs Bolt T-Shirt"
    ]

    for product in products:
        inventory.add_product(product)

    inventory.open_cart()

    assert cart.get_item_count() == 2

    for product in products:
        info = cart.get_product_info(product)
        assert info["quantity"] == 1
