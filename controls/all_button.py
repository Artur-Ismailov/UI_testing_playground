from controls.base_control import BaseControl


class AllButton(BaseControl):
    """Класс всех кнопок"""

    def __init__(self, page: Page, locator: Locator):
        super().__init__(page, locator)

    def get_button_by_name(self, name: str):
        """Получить кнопку по названию"""
        return self.locator.get_by_role("button", name=name)

    def click_button_by_name(self, name: str):
        """Кликнуть на кнопку по названию"""
        self.get_button_by_name(name).click()
