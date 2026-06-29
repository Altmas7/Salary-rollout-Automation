from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.people_page import PeoplePage
from pages.payroll_page import PayrollPage



def test_salary_flow():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=500,
            args=["--start-maximized"]
        )

        context = browser.new_context(
            viewport=None
        )

        page = browser.new_page(no_viewport=True)

        login = LoginPage(page)

        login.login()

        page.wait_for_timeout(5000)


        # Open People List & Search Rider
        people = PeoplePage(page)
        people.search_rider()

        # Open Draft Payroll
        payroll = PayrollPage(page)
        payroll.open_draft_payroll()
        payroll.rollout_payroll()
        login.logout_and_login_verifier()
        payroll.approve_rollout()

        login.logout_and_login_finance()

        payroll.final_approve()

        page.wait_for_timeout(5000)

        browser.close()