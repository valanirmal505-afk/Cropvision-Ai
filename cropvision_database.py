import sqlite3
import json
from datetime import datetime
from cropvision_config import DATABASE_PATH


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS prediction_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                crop TEXT NOT NULL,
                disease TEXT NOT NULL,
                confidence REAL NOT NULL,
                image_filename TEXT,
                predictions_json TEXT,
                language TEXT DEFAULT 'en',
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()


def save_prediction(
    crop,
    disease,
    confidence,
    image_filename=None,
    predictions=None,
    language="en"
):
    initialize_database()

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO prediction_history (
                crop,
                disease,
                confidence,
                image_filename,
                predictions_json,
                language,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            crop,
            disease,
            float(confidence),
            image_filename,
            json.dumps(predictions or []),
            language,
            datetime.now().isoformat(timespec="seconds")
        ))

        return cursor.lastrowid


def get_prediction_history(limit=50):
    initialize_database()

    with get_connection() as connection:
        rows = connection.execute("""
            SELECT *
            FROM prediction_history
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

        return [dict(row) for row in rows]


def get_prediction_by_id(prediction_id):
    initialize_database()

    with get_connection() as connection:
        row = connection.execute("""
            SELECT *
            FROM prediction_history
            WHERE id = ?
        """, (prediction_id,)).fetchone()

        return dict(row) if row else None


def delete_prediction(prediction_id):
    initialize_database()

    with get_connection() as connection:
        cursor = connection.execute("""
            DELETE FROM prediction_history
            WHERE id = ?
        """, (prediction_id,))

        return cursor.rowcount > 0