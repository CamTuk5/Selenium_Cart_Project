
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


# TC_CART_01: Kiểm tra giỏ hàng trống ban đầu
def test_TC_CART_01(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    assert inventory.get_cart_count() == 0

    inventory.open_cart()

    assert "cart.html" in logged_in_driver.current_url
    assert cart.is_empty()
    assert cart.is_continue_shopping_visible()
    assert cart.is_checkout_visible()


# TC_CART_02: Thêm một sản phẩm từ Inventory
def test_TC_CART_02(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    product = "Sauce Labs Bolt T-Shirt"

    assert inventory.get_cart_count() == 0

    inventory.add_product(product)

    assert inventory.get_product_button_text(product) == "Remove"
    assert inventory.get_cart_count() == 1

    inventory.open_cart()

    assert cart.get_item_count() == 1
    assert product in cart.get_product_names()


# TC_CART_03: Thêm nhiều sản phẩm
def test_TC_CART_03(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Onesie"
    ]

    assert inventory.get_cart_count() == 0

    for product in products:
        inventory.add_product(product)

    for product in products:
        assert inventory.get_product_button_text(product) == "Remove"

    assert inventory.get_cart_count() == 3

    inventory.open_cart()

    assert cart.get_item_count() == 3
    assert set(cart.get_product_names()) == set(products)


# TC_CART_04: Thêm sản phẩm từ trang chi tiết
def test_TC_CART_04(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    product = "Sauce Labs Fleece Jacket"

    assert inventory.get_cart_count() == 0

    inventory.open_product_detail(product)
    inventory.add_product_from_detail()

    assert inventory.get_detail_button_text() == "Remove"
    assert inventory.get_cart_count() == 1

    inventory.open_cart()

    assert cart.get_item_count() == 1
    assert product in cart.get_product_names()


# TC_CART_05: Kiểm tra thông tin sản phẩm trong giỏ
def test_TC_CART_05(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    product = "Sauce Labs Backpack"

    expected_price = inventory.get_product_price(product)
    expected_description = inventory.get_product_description(product)

    inventory.add_product(product)
    inventory.open_cart()

    info = cart.get_product_info(product)

    assert info["name"] == product
    assert info["price"] == expected_price
    assert info["description"] == expected_description
    assert info["quantity"] == 1


# TC_CART_06: Xóa sản phẩm trực tiếp tại Inventory
def test_TC_CART_06(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    product = "Sauce Labs Backpack"

    assert inventory.get_cart_count() == 0

    inventory.add_product(product)

    assert inventory.get_cart_count() == 1
    assert inventory.get_product_button_text(product) == "Remove"

    inventory.remove_product(product)

    assert inventory.get_product_button_text(product) == "Add to cart"
    assert inventory.get_cart_count() == 0

    inventory.open_cart()

    assert cart.is_empty()
    assert product not in cart.get_product_names()
