# Bring in Playwright's "expect" tool so we can verify results
from playwright.sync_api import expect

# Pytest sees "test_" and asks File 4 (conftest.py) for login_page, inventory_page, and cart_page
def test_add_item_and_view_in_cart(login_page, inventory_page, cart_page):
    # 1. Log in using File 1 (Chrome automatically moves to the Products screen)
    login_page.login("standard_user", "secret_sauce")
    # Check that the heading on File 2 says "Products"
    expect(inventory_page.page_title).to_have_text("Products")

    # 2. Click "Add to cart" on the backpack using File 2
    inventory_page.add_backpack_to_cart()
    # Check that the red cart badge on File 2 shows "1"
    expect(inventory_page.cart_badge).to_have_text("1")

    # 3. Click the cart icon using File 2 (Chrome automatically moves to the Cart screen)
    inventory_page.open_cart()
    # Check that "Sauce Labs Backpack" appears inside File 3
    expect(cart_page.cart_item_name).to_have_text("Sauce Labs Backpack")
 