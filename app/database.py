import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent.parent / "products.db"


def init_db():
    connection = sqlite3.connect(DB_PATH)

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL
            )
        """)

        count = connection.execute(
            "SELECT COUNT(*) FROM products"
        ).fetchone()[0]

        if count == 0:
            connection.executemany(
                "INSERT INTO products (name, price) VALUES (?, ?)",
                [
                    ("Ноутбук", 54990.00),
                    ("Мышь", 1290.00),
                    ("Клавиатура", 2490.00),
                ],
            )

        connection.commit()
    finally:
        connection.close()


def get_products():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    try:
        rows = connection.execute(
            "SELECT id, name, price FROM products ORDER BY id"
        ).fetchall()

        return [dict(row) for row in rows]
    finally:
        connection.close()

def get_product(product_id: int):
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    try:
        row = connection.execute(
            "SELECT id, name, price FROM products WHERE id = ?",
            (product_id,),
        ).fetchone()

        if row is None:
            return None

        return dict(row)
    finally:
        connection.close()

def create_product(name: str, price: float):
    connection = sqlite3.connect(DB_PATH)

    try:
        cursor = connection.execute(
            "INSERT INTO products (name, price) VALUES (?, ?)",
            (name, price),
        )
        connection.commit()

        product_id = cursor.lastrowid
        return {
            "id": product_id,
            "name": name,
            "price": price,
        }
    finally:
        connection.close()

def delete_product(product_id: int):
    connection = sqlite3.connect(DB_PATH)

    try:
        cursor = connection.execute(
            "DELETE FROM products WHERE id = ?",
            (product_id,),
        )
        connection.commit()

        return cursor.rowcount > 0
    finally:
        connection.close()

def update_product(product_id: int, name: str, price: float):
    connection = sqlite3.connect(DB_PATH)

    try:
        cursor = connection.execute(
            "UPDATE products SET name = ?, price = ? WHERE id = ?",
            (name, price, product_id),
        )
        connection.commit()

        return cursor.rowcount > 0
    finally:
        connection.close()