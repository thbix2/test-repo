from selenium import webdriver

from login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage


def test_saucedemo_purchase():
    driver = webdriver.Firefox()

    try:
        # Авторизация
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(
            "standard_user",
            "secret_sauce"
        )

        # Добавление товаров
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

        # Переход в корзину
        inventory_page.open_cart()

        cart_page = CartPage(driver)
        items = cart_page.get_item_names()

        # Переход к оформлению заказа
        cart_page.checkout()

        checkout_page = CheckoutPage(driver)

        checkout_page.fill_customer_info(
            "Ivan",
            "Petrov",
            "12345"
        )

        checkout_page.continue_checkout()

        # Получение итоговой суммы
        total = checkout_page.get_total()

    finally:
        driver.quit()

    # Проверки
    assert items == [
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Onesie"
    ]

    assert total == "Total: $58.29"
