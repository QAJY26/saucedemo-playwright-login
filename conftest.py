# Bring in pytest so we can create automatic setup fixtures
import pytest
# Bring in our 3 page blueprints from the "pages" folder
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

# Slow down the browser for debugging
@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "slow_mo": 2000,
    }


# Pytest runs this automatically whenever a test asks for "login_page"
@pytest.fixture
def login_page(page):
    # Create the Login object using Chrome's "page"
    lp = LoginPage(page)
    # Open https://saucedemo.com in Chrome
    lp.navigate()
    # Hand the ready-to-use "lp" object to the test
    return lp

# Pytest runs this automatically whenever a test asks for "inventory_page"
@pytest.fixture
def inventory_page(page):
    # Create and hand over the Products object (uses the same Chrome tab)
    return InventoryPage(page)

# Pytest runs this automatically whenever a test asks for "cart_page"
@pytest.fixture
def cart_page(page):
    # Create and hand over the Cart object (uses the same Chrome tab)
    return CartPage(page)
