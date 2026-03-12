import re
from playwright.sync_api import Page, expect
class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.get_started_link = page.get_by_role("link", name="Get started")
        self.heading_installation = page.get_by_role("heading", name="Installation")

    def goto(self):
        self.page.goto("https://playwright.dev/")

    def click_get_started(self):
        self.get_started_link.click()

    def expect_installation_heading(self):
        expect(self.heading_installation).to_be_visible()

    def expect_title(self):
        expect(self.page).to_have_title(re.compile("Playwright"))