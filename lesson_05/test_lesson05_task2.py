from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_form_submission():
    driver = webdriver.Chrome()

    try:
        driver.get("https://httpbin.qa-territory.online/forms/post")

        name_field = driver.find_element(By.NAME, "custname")
        name_field.send_keys("Тест")

        submit_button = driver.find_element(
            By.XPATH, "//button[text()='Submit']"
        )
        submit_button.click()

        WebDriverWait(driver, 10).until(
            EC.url_changes("https://httpbin.qa-territory.online/forms/post")
        )

        assert driver.current_url.endswith("/forms/post/submitted")

    finally:
        driver.quit()
