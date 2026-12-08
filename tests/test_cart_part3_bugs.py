import pytest
from pages.inventory_page import InventoryPage


@pytest.mark.parametrize("product", ["Sauce Labs Backpack"])
def test_TC_13(problem_user_driver, product):
    inventory = InventoryPage(problem_user_driver)

    assert "inventory.html" in problem_user_driver.current_url
    inventory.add_product(product)
    assert inventory.get_cart_count() == 1

    inventory.remove_product(product)

    assert inventory.get_product_button_text(product) == "Add to cart"
    assert inventory.get_cart_count() == 0


@pytest.mark.parametrize("product", ["Sauce Labs Bolt T-Shirt"])
def test_TC_14(problem_user_driver, product):
    inventory = InventoryPage(problem_user_driver)

    assert "inventory.html" in problem_user_driver.current_url
    assert inventory.get_cart_count() == 0

    inventory.add_product(product)

    assert inventory.get_product_button_text(product) == "Remove"
    assert inventory.get_cart_count() == 1