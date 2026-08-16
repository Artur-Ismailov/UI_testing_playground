from playwright.sync_api import Page, Locator


class BaseControl:
    """Базовый контрол для кнопок"""

    def __init__(self, page: Page, locator: Locator):
        self.page = page
        self.locator = locator

    def click(self):
        """Клик по элементу"""
        self.locator.click()

    def is_visible(self):
        """Првоерка видимсти элемента"""
        return self.locator.is_visible()

    def is_enabled(self):
        """Проверка доступности/кликабелности элемента"""
        return self.locator.is_enabled()