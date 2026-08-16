from playwright.sync_api import Page, Locator

class TaskLinksSection:
    """Секция ссылок заданий"""

    def __init__(self, page: Page, locator):
        self.page = page
        self.locator = locator

    def get_link_task_by_name(self, name: str):
        """Получить ссылку на задание по названию"""
        return self.locator.get_by_role("link", name=name)

    def click_task_by_name(self, name: str):
        """Кликнуть на ссылку задания по названию"""
        self.get_link_task_by_name(name).click()