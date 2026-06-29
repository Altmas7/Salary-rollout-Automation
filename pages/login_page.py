from config.config import (
    URL,
    EMAIL,
    PASSWORD,
    VERIFY_EMAIL,
    VERIFY_PASSWORD,
    FINANCE_EMAIL,
    FINANCE_PASSWORD
)

class LoginPage:

    def __init__(self, page):
        self.page = page

    def login(self):

        # Open Login Page
        self.page.goto(URL)

        self._perform_login(
            EMAIL,
            PASSWORD,
            "screenshots/00_login.png"
        )

    def logout_and_login_verifier(self):

        # Click Logout
        self.page.locator(
            "img[src*='logOut.svg']"
        ).click()

        # Wait for Login Page
        self.page.locator("#emailId").wait_for(
            state="visible",
            timeout=60000
        )

        self.page.locator("#floatingPassword").wait_for(
            state="visible",
            timeout=60000
        )

        self.page.screenshot(
            path="screenshots/29_logged_out.png"
        )

        self._perform_login(
            VERIFY_EMAIL,
            VERIFY_PASSWORD,
            "screenshots/31_verifier_logged_in.png"
        )

    def _perform_login(self, email, password, screenshot_path):

        # Email
        email_box = self.page.locator("#emailId")
        email_box.fill(email)

        # Password
        password_box = self.page.locator("#floatingPassword")
        password_box.fill(password)

        # Trigger Angular validation
        password_box.press("Tab")

        self.page.wait_for_timeout(1000)

        # Sign In Button
        signin_btn = self.page.locator("button[type='submit']")

        signin_btn.wait_for(
            state="visible",
            timeout=60000
        )

        print("Button Visible :", signin_btn.is_visible())
        print("Button Enabled :", signin_btn.is_enabled())

        # self.page.screenshot(
        #     path="screenshots/before_signin.png",
        #     full_page=True
        # )

        # Click Sign In
        try:
            signin_btn.click(timeout=10000)
        except Exception:
            print("Normal click failed. Trying force click...")
            signin_btn.click(force=True)

        # Wait for Dashboard
        self.page.wait_for_load_state("domcontentloaded")

        self.page.wait_for_timeout(3000)

        self.page.screenshot(
            path=screenshot_path,
            full_page=True
        )

    def logout_and_login_finance(self):

        # Click Logout
        self.page.locator(
            "img[src*='logOut.svg']"
        ).click()

        # Wait for Login Page
        self.page.locator("#emailId").wait_for(
            state="visible",
            timeout=60000
        )

        self.page.locator("#floatingPassword").wait_for(
            state="visible",
            timeout=60000
        )

        self.page.screenshot(
            path="screenshots/40_logged_out_finance.png"
        )

        self._perform_login(
            FINANCE_EMAIL,
            FINANCE_PASSWORD,
            "screenshots/41_finance_logged_in.png"
        )