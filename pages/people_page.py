class PeoplePage:

    def __init__(self, page):
        self.page = page

    def search_rider(self):

        # Click User Roles icon
        self.page.locator("img[src*='userRoles.svg']").click()
        self.page.screenshot(
            path="screenshots/01_user_roles_clicked.png"
        )

        self.page.wait_for_timeout(2000)

        # Click People List
        self.page.get_by_text(
            "People List",
            exact=True
        ).click()
        self.page.screenshot(
            path="screenshots/02_people_list_opened.png"
        )

        self.page.wait_for_timeout(3000)

        # Click Search Icon
        self.page.locator("i.fa.fa-search").click()
        self.page.screenshot(
            path="screenshots/03_search_icon_clicked.png"
        )

        self.page.wait_for_timeout(1000)

        # Search Ravi
        self.page.locator(
            "input[placeholder='Search Existing People...']"
        ).fill("ravi")
        self.page.keyboard.press("Enter")
        self.page.screenshot(
            path="screenshots/04_rider_searched.png"
        )

        self.page.wait_for_timeout(3000)

        # Scroll to Rider ID
        self.page.get_by_text(
            "P03117",
            exact=True
        ).scroll_into_view_if_needed()

        self.page.screenshot(
            path="screenshots/05_rider_id_visible.png"
        )

        # Click Rider ID
        self.page.get_by_text(
            "P03117",
            exact=True
        ).click()

        self.page.wait_for_timeout(3000)

        self.page.screenshot(
            path="screenshots/06_rider_profile_opened.png"
        )

        # Click Add Salary Button
        self.page.get_by_role(
            "button",
            name="Add Salary"
        ).click()

        self.page.wait_for_timeout(3000)

        self.page.screenshot(
            path="screenshots/07_add_salary_clicked.png"
        )
        # Select Month - June 2026
        self.page.locator(
            "input[formcontrolname='payrollMonth']"
        ).fill("2026-06")

        self.page.screenshot(
            path="screenshots/07_month_selected.png"
        )

        # Select Cycle 1
        self.page.locator(
            "select[formcontrolname='cycle']"
        ).select_option("Cycle2")

        self.page.screenshot(
            path="screenshots/08_cycle_selected.png"
        )

        # Fill Petrol = 100
        self.page.locator(
            "input[formcontrolname='petrol']"
        ).fill("100")

        # Fill Bonus = 100
        self.page.locator(
            "input[formcontrolname='bonus']"
        ).fill("100")

        self.page.screenshot(
            path="screenshots/09_petrol_bonus_filled.png"
        )

        # Scroll to deductions section
        self.page.locator(
            "input[formcontrolname='codRecovery']"
        ).scroll_into_view_if_needed()

        self.page.screenshot(
            path="screenshots/10_deduction_section_visible.png"
        )

        # Fill all deduction fields = 20

        self.page.locator(
            "input[formcontrolname='codRecovery']"
        ).fill("20")

        self.page.locator(
            "input[formcontrolname='lossShipment']"
        ).fill("20")

        self.page.locator(
            "input[formcontrolname='codDeduction']"
        ).fill("20")

        self.page.locator(
            "input[formcontrolname='breaches']"
        ).fill("20")

        self.page.locator(
            "input[formcontrolname='bgv']"
        ).fill("20")

        self.page.locator(
            "input[formcontrolname='otherDeduction']"
        ).fill("20")

        self.page.screenshot(
            path="screenshots/11_deductions_filled.png"
        )

        # Save Salary

        self.page.screenshot(
            path="screenshots/13_before_save.png"
        )

        self.page.get_by_role(
            "button",
            name="Save"
        ).click()

        self.page.wait_for_timeout(3000)

        self.page.screenshot(
            path="screenshots/14_salary_saved.png"
        )

        # Cancel Salary

        # self.page.screenshot(
        #     path="screenshots/13_before_cancel.png"
        # )

        # self.page.get_by_role(
        #     "button",
        #     name="Cancel"
        # ).click()

        # self.page.wait_for_timeout(3000)

        # self.page.screenshot(
        #     path="screenshots/14_salary_cancelled.png"
        # )