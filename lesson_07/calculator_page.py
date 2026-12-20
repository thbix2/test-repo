from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    URL = (
        "https://bonigarcia.dev/selenium-webdriver-java/"
        "slow-calculator.html"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)

    def open(self):
        self.driver.get(self.URL)

    def set_delay(self, delay):
        delay_field = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "delay")
            )
        )
        delay_field.clear()
        delay_field.send_keys(str(delay))

    def click_button(self, button_text):
        button = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//span[text()='{button_text}']"
                )
            )
        )
        button.click()

    def get_result(self, expected_result):
        self.wait.until(
            lambda driver: driver.find_element(
                By.CLASS_NAME, "screen"
            ).text == expected_result
        )

        return self.driver.find_element(
            By.CLASS_NAME, "screen"
        ).text
