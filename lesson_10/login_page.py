from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу авторизации.

        Args:
            driver (WebDriver): Экземпляр браузера Selenium.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self) -> None:
        """
        Открывает страницу авторизации.

        Args:
            Нет параметров.

        Returns:
            None: Метод ничего не возвращает.
        """
        self.driver.get(self.URL)

    def login(self, username: str, password: str) -> None:
        """
        Выполняет вход в интернет-магазин.

        Args:
            username (str): Имя пользователя.
            password (str): Пароль пользователя.

        Returns:
            None: Метод ничего не возвращает.
        """
        username_field = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "user-name")
            )
        )
        username_field.send_keys(username)

        password_field = self.driver.find_element(
            By.ID, "password"
        )
        password_field.send_keys(password)

        login_button = self.driver.find_element(
            By.ID, "login-button"
        )
        login_button.click()
