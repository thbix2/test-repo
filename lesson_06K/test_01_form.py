from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def test_form_validation():
    driver = webdriver.Edge()

    try:
        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "data-types.html"
        )

        wait = WebDriverWait(driver, 10)

        fields = {
            "first-name": "Иван",
            "last-name": "Петров",
            "address": "Ленина, 55-3",
            "e-mail": "test@skypro.com",
            "phone": "+7985899998787",
            "city": "Москва",
            "country": "Россия",
            "job-position": "QA",
            "company": "SkyPro",
        }

        for name, value in fields.items():
            field = wait.until(
                lambda d: d.find_element(By.NAME, name)
            )
            field.send_keys(value)

        submit_button = wait.until(
            lambda d: d.find_element(
                By.CSS_SELECTOR, "button[type='submit']"
            )
        )
        submit_button.click()

        wait.until(
            lambda d: "data-types-submitted.html" in d.current_url
        )

        wait.until(
            lambda d: "alert-danger" in
            d.find_element(By.ID, "zip-code").get_attribute("class")
        )

        zip_code = driver.find_element(By.ID, "zip-code")
        assert "alert-danger" in zip_code.get_attribute("class")

        for name in fields:
            field = wait.until(
                lambda d: d.find_element(By.ID, name)
            )
            assert "alert-success" in field.get_attribute("class"), (
                f"Поле {name} не стало зелёным"
            )

    finally:
        driver.quit()
