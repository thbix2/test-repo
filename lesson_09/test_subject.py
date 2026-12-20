import uuid

from sqlalchemy import text

from lesson_09.config import engine


def test_add_subject():
    title = f"Тестовый предмет {uuid.uuid4()}"
    subject_id = None

    try:
        with engine.begin() as connection:
            result = connection.execute(
                text(
                    "INSERT INTO subject (subject_title) "
                    "VALUES (:title) RETURNING subject_id"
                ),
                {"title": title},
            )
            subject_id = result.scalar_one()

            saved_title = connection.execute(
                text(
                    "SELECT subject_title FROM subject "
                    "WHERE subject_id = :id"
                ),
                {"id": subject_id},
            ).scalar_one()

            assert saved_title == title

    finally:
        if subject_id is not None:
            with engine.begin() as connection:
                connection.execute(
                    text("DELETE FROM subject WHERE subject_id = :id"),
                    {"id": subject_id},
                )


def test_update_subject():
    original_title = f"Старое название {uuid.uuid4()}"
    updated_title = f"Новое название {uuid.uuid4()}"
    subject_id = None

    try:
        with engine.begin() as connection:
            result = connection.execute(
                text(
                    "INSERT INTO subject (subject_title) "
                    "VALUES (:title) RETURNING subject_id"
                ),
                {"title": original_title},
            )
            subject_id = result.scalar_one()

            connection.execute(
                text(
                    "UPDATE subject SET subject_title = :title "
                    "WHERE subject_id = :id"
                ),
                {"title": updated_title, "id": subject_id},
            )

            saved_title = connection.execute(
                text(
                    "SELECT subject_title FROM subject "
                    "WHERE subject_id = :id"
                ),
                {"id": subject_id},
            ).scalar_one()

            assert saved_title == updated_title

    finally:
        if subject_id is not None:
            with engine.begin() as connection:
                connection.execute(
                    text("DELETE FROM subject WHERE subject_id = :id"),
                    {"id": subject_id},
                )


def test_delete_subject():
    title = f"Предмет для удаления {uuid.uuid4()}"
    subject_id = None

    try:
        with engine.begin() as connection:
            result = connection.execute(
                text(
                    "INSERT INTO subject (subject_title) "
                    "VALUES (:title) RETURNING subject_id"
                ),
                {"title": title},
            )
            subject_id = result.scalar_one()

            connection.execute(
                text("DELETE FROM subject WHERE subject_id = :id"),
                {"id": subject_id},
            )

            deleted_subject = connection.execute(
                text(
                    "SELECT subject_id FROM subject "
                    "WHERE subject_id = :id"
                ),
                {"id": subject_id},
            ).scalar_one_or_none()

            assert deleted_subject is None

    finally:
        if subject_id is not None:
            with engine.begin() as connection:
                connection.execute(
                    text("DELETE FROM subject WHERE subject_id = :id"),
                    {"id": subject_id},
                )
