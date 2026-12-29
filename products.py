
import sqlite3
import database
from logger import logger


def add_product(name, sku, price, quantity):
    name = name.strip()
    sku = sku.strip().upper()

    if not name or not sku:
        raise ValueError("Product name and SKU cannot be empty.")

    if price <= 0:
        raise ValueError("Price must be greater than zero.")

    if quantity < 0:
        raise ValueError("Quantity cannot be negative.")

    try:
        with database.get_connection() as conn:
            cursor = conn.execute(
                """INSERT INTO products
                   (name, sku, price, quantity)
                   VALUES (?, ?, ?, ?)""",
                (name, sku, price, quantity)
            )
            product_id = cursor.lastrowid

        logger.info("Product added: %s", name)
        return product_id

    except sqlite3.IntegrityError:
        raise ValueError("This SKU already exists.")


def view_products():
    with database.get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM products ORDER BY id"
        ).fetchall()

    return [dict(row) for row in rows]


def get_product(product_id):
    with database.get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM products WHERE id = ?",
            (product_id,)
        ).fetchone()

    return dict(row) if row else None


def update_product(product_id, name, sku, price):
    name = name.strip()
    sku = sku.strip().upper()

    if not name or not sku:
        raise ValueError("Product name and SKU cannot be empty.")

    if price <= 0:
        raise ValueError("Price must be greater than zero.")

    try:
        with database.get_connection() as conn:
            cursor = conn.execute(
                """UPDATE products
                   SET name = ?, sku = ?, price = ?
                   WHERE id = ?""",
                (name, sku, price, product_id)
            )

            if cursor.rowcount == 0:
                raise ValueError("Product not found.")

        logger.info("Product updated: ID %s", product_id)

    except sqlite3.IntegrityError:
        raise ValueError("This SKU already exists.")


def delete_product(product_id):
    try:
        with database.get_connection() as conn:
            cursor = conn.execute(
                "DELETE FROM products WHERE id = ?",
                (product_id,)
            )

            if cursor.rowcount == 0:
                raise ValueError("Product not found.")

        logger.info("Product deleted: ID %s", product_id)

    except sqlite3.IntegrityError:
        raise ValueError(
            "Cannot delete a product with existing sales records."
        )

