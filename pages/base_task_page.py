from playwright.sync_api import Page


class BaseTaskPage:
    """Базовый класс для всех страниц заданий"""
    def __init__(self, page: Page):
        self.page = page
