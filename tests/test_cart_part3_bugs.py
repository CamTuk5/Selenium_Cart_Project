from pages.inventory_page import InventoryPage


# ==========================================================
# TC_13: Xóa sản phẩm ngay tại trang danh sách với problem_user
# (Bắt bug thật: Nút Remove trên trang Inventory không hoạt động)
# ==========================================================
def test_TC_13(problem_user_driver):
    inventory = InventoryPage(problem_user_driver)
    product = "Sauce Labs Backpack"

    # Precondition: Thêm sản phẩm thành công vào giỏ hàng
    assert "inventory.html" in problem_user_driver.current_url
    inventory.add_product(product)
    assert inventory.get_cart_count() == 1

    # Test Steps: Bấm nút Remove tại trang danh sách (sẽ chờ 10s rồi báo lỗi vì nút bị liệt)
    inventory.remove_product(product)

    # Expected Result
    assert inventory.get_product_button_text(product) == "Add to cart"
    assert inventory.get_cart_count() == 0


# ==========================================================
# TC_14: Thêm sản phẩm Sauce Labs Fleece Jacket với problem_user
# (Bắt bug thật: Nút Add to cart của sản phẩm này bị liệt)
# ==========================================================
def test_TC_14(problem_user_driver):
    inventory = InventoryPage(problem_user_driver)
    product = "Sauce Labs Fleece Jacket"

    # Precondition
    assert "inventory.html" in problem_user_driver.current_url
    assert inventory.get_cart_count() == 0

    # Test Steps: Bấm nút Add to cart (sẽ chờ 10s rồi báo lỗi vì không thêm được)
    inventory.add_product(product)

    # Expected Result
    assert inventory.get_product_button_text(product) == "Remove"
    assert inventory.get_cart_count() == 1