from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def test_slow_calculator():
    driver = webdriver.Chrome()

    try:
        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

        wait = WebDriverWait(driver, 60)

        delay_field = wait.until(
            lambda d: d.find_element(
                By.ID, "delay"
            )
        )
        delay_field.clear()
        delay_field.send_keys("45")

        buttons = ["7", "+", "8", "="]

        for button_text in buttons:
            button = wait.until(
                lambda d: d.find_element(
                    By.XPATH,
                    f"//span[text()='{button_text}']"
                )
            )
            button.click()

        result = wait.until(
            lambda d: (
                d.find_element(
                    By.CLASS_NAME, "screen"
                ).text == "15"
            )
        )

        assert result

    finally:
        driver.quit()
