import sqlite3
import os

# Project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, "database.db")


def connection():
    return sqlite3.connect(DATABASE)


def add_review(hospital, username, rating, review):

    conn = connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO reviews
        (hospital, username, rating, review)
        VALUES (?, ?, ?, ?)
        """,
        (hospital, username, rating, review)
    )

    conn.commit()
    conn.close()


def get_reviews(hospital):

    conn = connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT username, rating, review
        FROM reviews
        WHERE hospital = ?
        ORDER BY id DESC
        """,
        (hospital,)
    )

    rows = cur.fetchall()

    conn.close()

    return rows