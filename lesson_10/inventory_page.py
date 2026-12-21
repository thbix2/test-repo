from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу каталога товаров.

        Args:
            driver (WebDriver): Экземпляр браузера Selenium.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def add_product(self, product_id: str) -> None:
        """
        Добавляет товар в корзину.

        Args:
            product_id (str): Идентификатор кнопки добавления товара.

        Returns:
            None: Метод ничего не возвращает.
        """
        button = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, product_id)
            )
        )
        button.click()

    def open_cart(self) -> None:
        """
        Открывает корзину покупок.

        Args:
            Нет параметров.

        Returns:
            None: Метод ничего не возвращает.
        """
        cart = self.wait.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "shopping_cart_link")
            )
        )
        cart.click()
