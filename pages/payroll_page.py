from config.config import (
    PAYROLL_YEAR,
    ROLLOUT_MONTH,
    ROLLOUT_CYCLE
)


class PayrollPage:

    def __init__(self, page):
        self.page = page

    def open_draft_payroll(self):

        # Expand Payroll Menu
        self.page.locator(
            "i.menu-collapse-icon.fa-angle-right"
        ).first.click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/16_first_menu_expanded.png"
        )

        # Click Draft Payroll
        self.page.get_by_text(
            "Draft Payroll",
            exact=True
        ).click()

        self.page.wait_for_timeout(3000)

        self.page.screenshot(
            path="screenshots/18_draft_payroll_opened.png"
        )

    def rollout_payroll(self):

        # Click Rollout
        self.page.get_by_role(
            "button",
            name="Rollout"
        ).click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/19_rollout_popup_opened.png"
        )

        # Select Year
        self.page.locator(
            "select[formcontrolname='rollOutYear']"
        ).select_option(PAYROLL_YEAR)

        self.page.screenshot(
            path="screenshots/20_year_selected.png"
        )

        # Select Month
        self.page.locator(
            "select[formcontrolname='rollOutMonth']"
        ).select_option(ROLLOUT_MONTH)

        self.page.screenshot(
            path="screenshots/21_month_selected.png"
        )

        # Select Cycle
        self.page.locator(
            "select[formcontrolname='cycle']"
        ).select_option(ROLLOUT_CYCLE)

        self.page.screenshot(
            path="screenshots/22_cycle_selected.png"
        )

                # Click Submit
        self.page.get_by_text(
            "Submit",
            exact=True
        ).click()

        self.page.wait_for_timeout(3000)

        self.page.screenshot(
            path="screenshots/23_submit_clicked.png"
        )

                # Click Close (X) icon
        self.page.locator(
            "i.close-icon"
        ).click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/24_popup_closed.png"
        )

        # Wait for Roll Out button to appear
        rollout_btn = self.page.get_by_role(
            "button",
            name="Roll Out"
        )

        rollout_btn.wait_for(
            state="visible",
            timeout=120000  # Wait up to 2 minutes
        )

        self.page.screenshot(
            path="screenshots/25_rollout_button_visible.png"
        )

        # Click Roll Out
        rollout_btn.click()

        self.page.wait_for_load_state("networkidle")

        self.page.screenshot(
            path="screenshots/26_rollout_clicked.png"
        )

        # Wait for Send For Verification button
        send_btn = self.page.get_by_role(
            "button",
            name="Send For Verification"
        )

        send_btn.wait_for(
            state="visible",
            timeout=120000
        )

        self.page.screenshot(
            path="screenshots/27_send_for_verification_visible.png"
        )

        # Click Send For Verification
        send_btn.click()

        self.page.wait_for_load_state("networkidle")

        self.page.screenshot(
            path="screenshots/28_sent_for_verification.png"
        )

    def approve_rollout(self):

        # Click People/User Roles
        self.page.locator(
            "img[src*='userRoles.svg']"
        ).click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/32_people_clicked.png"
        )

        # Expand Payroll Menu
        self.page.locator(
            "i.menu-collapse-icon.fa-angle-right"
        ).first.click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/33_payroll_menu_expanded.png"
        )

        # Click Cycles
        self.page.get_by_text(
            "Cycles",
            exact=True
        ).click()

        self.page.wait_for_timeout(3000)

        self.page.screenshot(
            path="screenshots/34_cycles_opened.png"
        )

        # Close Sidebar
        self.page.locator(
            "i.close-icon"
        ).click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/35_sidebar_closed.png"
        )

        # Wait for Roll Out button
        rollout_btn = self.page.locator("button:has-text('Roll Out')").first
        self.page.screenshot(
            path="screenshots/36_rollout_button_visible.png"
        )

        # Click Roll Out
        rollout_btn.wait_for(state="visible", timeout=60000)
        rollout_btn.click()

        self.page.screenshot(
            path="screenshots/37_rollout_clicked.png"
        )

        # Wait for Approve & Continue button
        approve_btn = self.page.get_by_role(
            "button",
            name="Approve & Continue"
        )

        approve_btn.wait_for(
            state="visible",
            timeout=120000
        )

        self.page.screenshot(
            path="screenshots/38_approve_button_visible.png"
        )

        # Click Approve & Continue
        approve_btn.click()

        self.page.wait_for_load_state("networkidle")

        self.page.screenshot(
            path="screenshots/39_approved.png"
        )

    def final_approve(self):

        # Click People/User Roles
        self.page.locator(
            "img[src*='userRoles.svg']"
        ).click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/40_people_clicked_finance.png"
        )

        # Expand Payroll Menu
        self.page.locator(
            "i.menu-collapse-icon.fa-angle-right"
        ).first.click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/41_payroll_menu_expanded_finance.png"
        )

        # Click Cycles
        self.page.get_by_text(
            "Cycles",
            exact=True
        ).click()

        self.page.wait_for_timeout(3000)

        self.page.screenshot(
            path="screenshots/42_cycles_opened_finance.png"
        )

        # Close Sidebar
        self.page.locator(
            "i.close-icon"
        ).click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/43_sidebar_closed_finance.png"
        )

        # Click First Release Button
        release_btn = self.page.locator(
            "button:has-text('Release')"
        ).first

        release_btn.wait_for(
            state="visible",
            timeout=60000
        )

        release_btn.click()

        self.page.wait_for_timeout(2000)

        self.page.screenshot(
            path="screenshots/44_release_clicked.png"
        )

        # Tick Checkbox 1
        checkbox1 = self.page.locator(
            "#mat-mdc-checkbox-1-input"
        )

        checkbox1.wait_for(
            state="attached",
            timeout=30000
        )

        if not checkbox1.is_checked():
            checkbox1.check()

        # Tick Checkbox 2
        checkbox2 = self.page.locator(
            "#mat-mdc-checkbox-2-input"
        )

        if not checkbox2.is_checked():
            checkbox2.check()

        # Tick Checkbox 3
        checkbox3 = self.page.locator(
            "#mat-mdc-checkbox-3-input"
        )

        if not checkbox3.is_checked():
            checkbox3.check()

        self.page.wait_for_timeout(1000)

        self.page.screenshot(
            path="screenshots/45_checkboxes_selected.png"
        )

        # Click Approve & Continue
        approve_btn = self.page.locator(
            "button.final-approve-btn"
        )

        approve_btn.wait_for(
            state="visible",
            timeout=60000
        )

        approve_btn.click()

        self.page.wait_for_timeout(5000)

        self.page.screenshot(
            path="screenshots/46_finance_approved.png"
        )