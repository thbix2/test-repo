from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу оформления заказа.

        Args:
            driver (WebDriver): Экземпляр браузера Selenium.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def fill_customer_info(
        self,
        first_name: str,
        last_name: str,
        postal_code: str
    ) -> None:
        """
        Заполняет данные покупателя.

        Args:
            first_name (str): Имя покупателя.
            last_name (str): Фамилия покупателя.
            postal_code (str): Почтовый индекс.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.wait.until(
            EC.visibility_of_element_located((By.ID, "first-name"))
        ).send_keys(first_name)

        self.driver.find_element(
            By.ID, "last-name"
        ).send_keys(last_name)

        self.driver.find_element(
            By.ID, "postal-code"
        ).send_keys(postal_code)

    def continue_checkout(self) -> None:
        """
        Нажимает кнопку продолжения оформления заказа.

        Args:
            Нет параметров.

        Returns:
            None: Метод ничего не возвращает.
        """
        continue_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "continue"))
        )
        continue_button.click()

    def get_total(self) -> str:
        """
        Получает итоговую сумму заказа.

        Args:
            Нет параметров.

        Returns:
            str: Текст с итоговой суммой заказа.
        """
        total = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        )
        return total.text
