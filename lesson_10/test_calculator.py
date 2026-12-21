import allure
from selenium import webdriver

from lesson_10.calculator_page import CalculatorPage


@allure.title("Проверка работы медленного калькулятора")
@allure.description(
    "Проверка сложения двух чисел с установленной задержкой вычисления."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
def test_slow_calculator():
    driver = webdriver.Chrome()

    try:
        calculator = CalculatorPage(driver)

        with allure.step("Открыть страницу калькулятора"):
            calculator.open()

        with allure.step("Установить задержку 45 секунд"):
            calculator.set_delay(45)

        with allure.step("Ввести первое число 7"):
            calculator.click_button("7")

        with allure.step("Выбрать операцию сложения"):
            calculator.click_button("+")

        with allure.step("Ввести второе число 8"):
            calculator.click_button("8")

        with allure.step("Нажать кнопку равно"):
            calculator.click_button("=")

        with allure.step("Проверить результат вычисления"):
            result = calculator.get_result("15")
            assert result == "15"

    finally:
        driver.quit()
