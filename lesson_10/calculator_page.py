from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    URL = (
        "https://bonigarcia.dev/selenium-webdriver-java/"
        "slow-calculator.html"
    )

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу калькулятора.

        Args:
            driver (WebDriver): Экземпляр браузера Selenium.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)

    def open(self) -> None:
        """
        Открывает страницу калькулятора.

        Args:
            Нет параметров.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.driver.get(self.URL)

    def set_delay(self, delay: int) -> None:
        """
        Устанавливает задержку вычисления.

        Args:
            delay (int): Время задержки в секундах.

        Returns:
            None: Метод ничего не возвращает.
        """
        delay_field = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "delay")
            )
        )
        delay_field.clear()
        delay_field.send_keys(str(delay))

    def click_button(self, button_text: str) -> None:
        """
        Нажимает кнопку калькулятора.

        Args:
            button_text (str): Текст кнопки.

        Returns:
            None: Метод ничего не возвращает.
        """
        button = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//span[text()='{button_text}']"
                )
            )
        )
        button.click()

    def get_result(self, expected_result: str) -> str:
        """
        Ожидает появления ожидаемого результата вычисления.

        Args:
            expected_result (str): Ожидаемый результат вычисления.

        Returns:
            str: Текст результата на экране калькулятора.
        """
        self.wait.until(
            lambda driver: driver.find_element(
                By.CLASS_NAME, "screen"
            ).text == expected_result
        )

        return self.driver.find_element(
            By.CLASS_NAME, "screen"
        ).text
