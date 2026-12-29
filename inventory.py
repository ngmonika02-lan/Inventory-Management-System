
import database
from logger import logger


def restock_product(product_id, quantity):
    if quantity <= 0:
        raise ValueError("Restock quantity must be greater than zero.")

    with database.get_connection() as conn:
        cursor = conn.execute(
            """UPDATE products
               SET quantity = quantity + ?
               WHERE id = ?""",
            (quantity, product_id)
        )

        if cursor.rowcount == 0:
            raise ValueError("Product not found.")

    logger.info("Product %s restocked by %s units", product_id, quantity)


def check_stock():
    with database.get_connection() as conn:
        rows = conn.execute(
            """SELECT id, name, sku, quantity
               FROM products ORDER BY quantity ASC"""
        ).fetchall()

    return [dict(row) for row in rows]


def low_stock_products(limit=5):
    with database.get_connection() as conn:
        rows = conn.execute(
            """SELECT id, name, sku, quantity
               FROM products
               WHERE quantity <= ?
               ORDER BY quantity ASC""",
            (limit,)
        ).fetchall()

    return [dict(row) for row in rows]
