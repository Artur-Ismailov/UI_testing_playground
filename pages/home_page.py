from playwright.sync_api import Page
from components.task_links_section import TaskLinksSection


class HomePage:
    """Главная страница сайта"""

    def __init__(self, page: Page):
        self.page = page
        self.url = "http://www.uitestingplayground.com"
        self._task_links_section = TaskLinksSection(page, locator= page.locator(".container"))

    def open(self):
        self.page.goto(self.url)

    def open_task_by_name(self, name: str):
        self._task_links_section.click_task_by_name(name)