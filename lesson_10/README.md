Домашнее задание №10. UI-автотесты с Allure

Описание проекта

Проект содержит UI-автотесты с использованием Selenium, pytest и паттерна Page Object.

Для формирования тестовых отчётов используется Allure.

Структура проекта

calculator_page.py — Page Object калькулятора.

login_page.py — Page Object страницы авторизации.

inventory_page.py — Page Object каталога товаров.

cart_page.py — Page Object корзины.

checkout_page.py — Page Object оформления заказа.

test_calculator.py — автотест калькулятора.

test_shop.py — автотест покупки товаров.

Установка зависимостей

Установить необходимые библиотеки:

python -m pip install selenium pytest allure-pytest

Для работы Allure необходимо отдельно установить Java и Allure Commandline.

Запуск автотестов

Из корневой папки репозитория выполнить:

python -m pytest lesson_10 -v --alluredir=allure-results

Просмотр Allure-отчёта

После выполнения тестов запустить:

allure serve allure-results

Команда сформирует отчёт и откроет его в браузере.

Папки allure-results и allure-report не добавляются в Git.