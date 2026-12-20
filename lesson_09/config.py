import os

from sqlalchemy import URL, create_engine


DB_USER = os.getenv("SKYPRO_DB_USER", "postgres")
DB_PASSWORD = os.getenv("SKYPRO_DB_PASSWORD")
DB_HOST = os.getenv("SKYPRO_DB_HOST", "localhost")
DB_PORT = os.getenv("SKYPRO_DB_PORT", "5432")
DB_NAME = os.getenv("SKYPRO_DB_NAME", "skypro")

if not DB_PASSWORD:
    raise RuntimeError(
        "Не задан пароль БД. Установите переменную SKYPRO_DB_PASSWORD."
    )

DATABASE_URL = URL.create(
    "postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME,
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
