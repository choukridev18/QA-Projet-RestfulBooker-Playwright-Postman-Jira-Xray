from playwright.sync_api import Page


class AdminPage:

    URL = "https://automationintesting.online"

    def __init__(self, page: Page):
        self.page = page

    def navigate(self) -> None:
        self.page.goto(self.URL)

    def click_admin(self) -> None:
        self.page.get_by_role("link", name="Admin").first.click()

    def login(self, username: str, password: str) -> None:
        self.page.get_by_label("Username").fill(username)
        self.page.get_by_label("Password").fill(password)
        self.page.get_by_role("button", name="Login").click()

    def is_on_admin_dashboard(self) -> bool:
        return self.page.url == f"{self.URL}/admin"

    def get_error_message(self) -> str:
        return self.page.locator('[class="alert alert-danger"]').inner_text()
