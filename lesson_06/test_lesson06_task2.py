import json

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait


def set_session_cookie(driver, session_value):
    driver.add_cookie({
        "name": "SESSION",
        "value": session_value,
        "domain": "gitflic.ru",
        "path": "/",
        "secure": True,
        "httpOnly": True,
        "sameSite": "Lax"
    })


def test_session_storage_auth():
    with open("lesson_06/cookies_local.json", encoding="utf-8") as file:
        cookies = json.load(file)

    driver = webdriver.Chrome()

    try:
        driver.get("https://gitflic.ru/")

        # Устанавливаем cookie первого пользователя
        set_session_cookie(driver, cookies["user1"]["SESSION"])
        driver.refresh()

        WebDriverWait(driver, 10).until(
            lambda browser: browser.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        driver.get("https://gitflic.ru/user/thibx2")
        url_user1 = driver.current_url

        # Очищаем cookies
        driver.delete_all_cookies()

        # Устанавливаем cookie второго пользователя
        set_session_cookie(driver, cookies["user2"]["SESSION"])
        driver.refresh()

        WebDriverWait(driver, 10).until(
            lambda browser: browser.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        driver.get("https://gitflic.ru/user/yulyabaranova27")
        url_user2 = driver.current_url

        assert url_user1 != url_user2

    finally:
        driver.quit()
