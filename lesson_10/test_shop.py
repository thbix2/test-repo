import allure
from selenium import webdriver

from lesson_10.login_page import LoginPage
from lesson_10.inventory_page import InventoryPage
from lesson_10.cart_page import CartPage
from lesson_10.checkout_page import CheckoutPage


@allure.title("Проверка оформления заказа в интернет-магазине")
@allure.description(
    "Проверка авторизации, добавления трех товаров в корзину "
    "и оформления заказа."
)
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.NORMAL)
def test_saucedemo_purchase():
    driver = webdriver.Firefox()

    try:
        with allure.step("Открыть страницу авторизации и войти"):
            login_page = LoginPage(driver)
            login_page.open()
            login_page.login(
                "standard_user",
                "secret_sauce"
            )

        with allure.step("Добавить три товара в корзину"):
            inventory_page = InventoryPage(driver)

            inventory_page.add_product(
                "add-to-cart-sauce-labs-backpack"
            )
            inventory_page.add_product(
                "add-to-cart-sauce-labs-bolt-t-shirt"
            )
            inventory_page.add_product(
                "add-to-cart-sauce-labs-onesie"
            )

        with allure.step("Открыть корзину и получить список товаров"):
            inventory_page.open_cart()

            cart_page = CartPage(driver)
            items = cart_page.get_item_names()

        with allure.step("Перейти к оформлению заказа"):
            cart_page.checkout()

        with allure.step("Заполнить данные покупателя"):
            checkout_page = CheckoutPage(driver)
            checkout_page.fill_customer_info(
                "Ivan",
                "Petrov",
                "12345"
            )

        with allure.step("Продолжить оформление заказа"):
            checkout_page.continue_checkout()

        with allure.step("Получить итоговую сумму заказа"):
            total = checkout_page.get_total()

    finally:
        driver.quit()

    with allure.step("Проверить список товаров в корзине"):
        assert items == [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie"
        ]

    with allure.step("Проверить итоговую сумму заказа"):
        assert total == "Total: $58.29"
