import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.parametrize("product", ["Sauce Labs Bolt T-Shirt"])
def test_TC_01(logged_in_driver, product):
    inventory = InventoryPage(logged_in_driver)

    assert "inventory.html" in logged_in_driver.current_url
    assert inventory.get_cart_count() == 0

    inventory.add_product(product)

    assert inventory.get_product_button_text(product) == "Remove"
    assert inventory.get_cart_count() == 1


@pytest.mark.parametrize("products", [[
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Onesie"
]])
def test_TC_02(logged_in_driver, products):
    inventory = InventoryPage(logged_in_driver)

    assert "inventory.html" in logged_in_driver.current_url
    assert inventory.get_cart_count() == 0

    for product in products:
        inventory.add_product(product)

    for product in products:
        assert inventory.get_product_button_text(product) == "Remove"

    assert inventory.get_cart_count() == 3


@pytest.mark.parametrize("product", ["Sauce Labs Fleece Jacket"])
def test_TC_03(logged_in_driver, product):
    inventory = InventoryPage(logged_in_driver)

    assert "inventory.html" in logged_in_driver.current_url
    assert inventory.get_cart_count() == 0

    inventory.open_product_detail(product)
    assert "inventory-item.html" in logged_in_driver.current_url

    inventory.add_product_from_detail()

    assert inventory.get_detail_button_text() == "Remove"
    assert inventory.get_cart_count() == 1


def test_TC_04(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    assert inventory.get_cart_count() == 0

    inventory.open_cart()

    assert "cart.html" in logged_in_driver.current_url
    assert cart.is_empty()
    assert cart.is_continue_shopping_visible()
    assert cart.is_checkout_visible()


@pytest.mark.parametrize("product, expected_price", [
    ("Sauce Labs Backpack", "$29.99")
])
def test_TC_05(logged_in_driver, product, expected_price):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    expected_description = inventory.get_product_description(product)

    inventory.add_product(product)
    inventory.open_cart()
    info = cart.get_product_info(product)

    assert "cart.html" in logged_in_driver.current_url
    assert info["name"] == product
    assert info["price"] == expected_price
    assert info["description"] == expected_description
    assert cart.is_continue_shopping_visible()
    assert cart.is_checkout_visible()


@pytest.mark.parametrize("products", [[
    "Test.allTheThings() T-Shirt (Red)",
    "Sauce Labs Bolt T-Shirt"
]])
def test_TC_06(logged_in_driver, products):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    for product in products:
        inventory.add_product(product)

    inventory.open_cart()
    assert cart.get_item_count() == 2

    for product in products:
        info = cart.get_product_info(product)
        assert info["quantity"] == 1, f"Số lượng mặc định của {product} không bằng 1"