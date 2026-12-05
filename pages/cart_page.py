# Create a blueprint (class) for everything on the Your Cart screen
class CartPage:
    # Runs automatically when we write CartPage(page)
    def __init__(self, page):
        # Save the same Chrome browser tab
        self.page = page
        # Save the Cart page web address
        self.url = "https://saucedemo.com"

        # Find and save the elements on the Cart screen
        self.cart_item_name = page.locator('[data-test="inventory-item-name"]')
        self.checkout_button = page.locator('[data-test="checkout"]')

    # Action 1: Click the Checkout button
    def click_checkout(self):
        self.checkout_button.click()
