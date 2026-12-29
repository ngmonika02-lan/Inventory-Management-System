
import database


def inventory_summary():
    with database.get_connection() as conn:
        product_data = conn.execute(
            """SELECT COUNT(*) AS product_count,
                      COALESCE(SUM(quantity), 0) AS total_units,
                      COALESCE(SUM(price * quantity), 0)
                      AS total_value
               FROM products"""
        ).fetchone()

        sales_data = conn.execute(
            """SELECT COUNT(*) AS total_sales,
                      COALESCE(SUM(total), 0) AS revenue
               FROM sales"""
        ).fetchone()

    return {
        "product_count": product_data["product_count"],
        "total_units": product_data["total_units"],
        "total_value": product_data["total_value"],
        "total_sales": sales_data["total_sales"],
        "revenue": sales_data["revenue"]
    }
