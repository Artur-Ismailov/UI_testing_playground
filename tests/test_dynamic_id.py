from playwright.sync_api import Page

from pages.base_task_page import BaseTaskPage
from pages.home_page import HomePage


def test_dynamic_id(page: Page):
    home_page = HomePage(page)
    home_page.open()
    home_page.open_task_by_name("Dynamic ID")
    task_page = BaseTaskPage(page)
