from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу корзины.

        Args:
            driver (WebDriver): Экземпляр браузера Selenium.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def get_item_names(self) -> list[str]:
        """
        Получает названия товаров в корзине.

        Args:
            Нет параметров.

        Returns:
            list[str]: Список названий товаров.
        """
        items = self.wait.until(
            EC.visibility_of_all_elements_located(
                (By.CLASS_NAME, "inventory_item_name")
            )
        )
        return [item.text for item in items]

    def checkout(self) -> None:
        """
        Нажимает кнопку перехода к оформлению заказа.

        Args:
            Нет параметров.

        Returns:
            None: Метод ничего не возвращает.
        """
        checkout_button = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "checkout")
            )
        )
        checkout_button.click()
