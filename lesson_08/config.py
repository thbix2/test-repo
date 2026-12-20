import os


BASE_URL = "https://yougile.com/api-v2"

API_TOKEN = os.getenv("YOUGILE_TOKEN")

if not API_TOKEN:
    raise RuntimeError(
        "Не задан токен API. Установите переменную YOUGILE_TOKEN."
    )

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}
