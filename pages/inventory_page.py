# Create a blueprint (class) for everything on the Products screen
class InventoryPage:
    # Runs automatically when we write InventoryPage(page)
    def __init__(self, page):
        # Save the same Chrome browser tab
        self.page = page
        # Save the Products page web address
        self.url = "https://saucedemo.com"

        # Find and save the elements on the Products screen
        self.page_title = page.locator('[data-test="title"]')
        self.add_backpack_btn = page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_icon = page.locator('[data-test="shopping-cart-link"]')

    # Action 1: Click the "Add to cart" button on the backpack
    def add_backpack_to_cart(self):
        self.add_backpack_btn.click()

    # Action 2: Click the shopping cart icon at the top right
    def open_cart(self):
        self.cart_icon.click()
