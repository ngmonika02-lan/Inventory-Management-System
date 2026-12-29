
import database
from logger import logger


def record_sale(product_id, quantity):
    if quantity <= 0:
        raise ValueError("Sale quantity must be greater than zero.")

    with database.get_connection() as conn:
        product = conn.execute(
            "SELECT * FROM products WHERE id = ?",
            (product_id,)
        ).fetchone()

        if product is None:
            raise ValueError("Product not found.")

        if product["quantity"] < quantity:
            raise ValueError("Insufficient stock available.")

        total = product["price"] * quantity

        conn.execute(
            """UPDATE products
               SET quantity = quantity - ?
               WHERE id = ?""",
            (quantity, product_id)
        )

        conn.execute(
            """INSERT INTO sales
               (product_id, quantity, unit_price, total)
               VALUES (?, ?, ?, ?)""",
            (product_id, quantity, product["price"], total)
        )

    logger.info("Sale recorded for product %s", product_id)
    return total


def view_sales():
    with database.get_connection() as conn:
        rows = conn.execute(
            """SELECT sales.id, products.name,
                      sales.quantity, sales.unit_price,
                      sales.total, sales.sold_at
               FROM sales
               JOIN products ON sales.product_id = products.id
               ORDER BY sales.id DESC"""
        ).fetchall()

    return [dict(row) for row in rows]
