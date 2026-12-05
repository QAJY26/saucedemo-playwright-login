# Create a blueprint (class) for everything on the Login screen
class LoginPage:
    # Runs automatically when we write LoginPage(page)
    def __init__(self, page):
        # Save the Chrome browser tab so all actions below can use it
        self.page = page
        # Save the Login page web address
        self.url = "https://saucedemo.com"

        # Find and save the elements on the Login screen
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_message = page.locator('[data-test="error"]')

    # Action 1: Open the Login webpage in Chrome
    def navigate(self):
        self.page.goto(self.url)

    # Action 2: Type username, type password, and click Login
    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
