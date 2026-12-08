from pages.inventory_page import InventoryPage


def test_TC_13(problem_user_driver):
    inventory = InventoryPage(problem_user_driver)
    product = "Sauce Labs Backpack"

    assert "inventory.html" in problem_user_driver.current_url
    inventory.add_product(product)
    assert inventory.get_cart_count() == 1

    inventory.remove_product(product)

    assert inventory.get_product_button_text(product) == "Add to cart"
    assert inventory.get_cart_count() == 0


def test_TC_14(problem_user_driver):
    inventory = InventoryPage(problem_user_driver)
    product = "Sauce Labs Bolt T-Shirt"

    assert "inventory.html" in problem_user_driver.current_url
    assert inventory.get_cart_count() == 0

    inventory.add_product(product)

    assert inventory.get_product_button_text(product) == "Remove"
    assert inventory.get_cart_count() == 1