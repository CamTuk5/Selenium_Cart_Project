import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.parametrize("product", ["Sauce Labs Bolt T-Shirt"])
def test_TC_07(logged_in_driver, product):
    inventory = InventoryPage(logged_in_driver)

    assert "inventory.html" in logged_in_driver.current_url
    inventory.add_product(product)
    assert inventory.get_cart_count() == 1

    inventory.remove_product(product)

    assert inventory.get_product_button_text(product) == "Add to cart"
    assert inventory.get_cart_count() == 0


@pytest.mark.parametrize("product", ["Sauce Labs Bike Light"])
def test_TC_08(logged_in_driver, product):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    inventory.add_product(product)
    inventory.open_cart()
    assert "cart.html" in logged_in_driver.current_url
    assert product in cart.get_product_names()

    cart.remove_product(product)

    assert product not in cart.get_product_names()
    assert cart.is_empty()
    assert cart.get_cart_count() == 0


def test_TC_09(logged_in_driver):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    inventory.open_cart()
    assert "cart.html" in logged_in_driver.current_url

    cart.continue_shopping()

    assert "inventory.html" in logged_in_driver.current_url


@pytest.mark.parametrize("product", ["Sauce Labs Backpack"])
def test_TC_10(logged_in_driver, product):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    inventory.add_product(product)
    inventory.open_cart()
    assert "cart.html" in logged_in_driver.current_url

    cart.checkout()

    assert "checkout-step-one.html" in logged_in_driver.current_url


@pytest.mark.parametrize("product", ["Sauce Labs Bolt T-Shirt"])
def test_TC_11(logged_in_driver, product):
    inventory = InventoryPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    inventory.add_product(product)
    assert inventory.get_cart_count() == 1

    logged_in_driver.refresh()
    assert inventory.get_cart_count() == 1

    inventory.open_cart()

    assert product in cart.get_product_names()
    assert cart.get_cart_count() == 1


@pytest.mark.parametrize("username, password, product", [
    ("standard_user", "secret_sauce", "Sauce Labs Backpack")
])
def test_TC_12(logged_in_driver, username, password, product):
    inventory = InventoryPage(logged_in_driver)
    login_page = LoginPage(logged_in_driver)
    cart = CartPage(logged_in_driver)

    inventory.add_product(product)
    assert inventory.get_cart_count() == 1

    inventory.logout()
    login_page.login(username, password)

    assert inventory.get_cart_count() == 1
    inventory.open_cart()
    assert product in cart.get_product_names()