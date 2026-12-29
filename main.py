
import database
import products
import inventory
import sales
import reports
from logger import logger


def display_products():
    items = products.view_products()

    if not items:
        print("No products available.")
        return

    print("\n--- PRODUCT LIST ---")

    for item in items:
        print(
            f"ID: {item['id']} | "
            f"Name: {item['name']} | "
            f"SKU: {item['sku']} | "
            f"Price: Rs.{item['price']:.2f} | "
            f"Quantity: {item['quantity']}"
        )


def display_menu():
    print("\n========== INVENTORY MANAGEMENT SYSTEM ==========")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Restock Product")
    print("6. Record Sale")
    print("7. View Sales")
    print("8. Check Stock")
    print("9. Low Stock Products")
    print("10. Inventory Report")
    print("0. Exit")
    print("=================================================")


def main():
    database.init_db()

    print("\nWelcome to Inventory Management System!")

    while True:
        display_menu()

        try:
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                name = input("Enter product name: ")
                sku = input("Enter product SKU: ")
                price = float(input("Enter price: "))
                quantity = int(input("Enter quantity: "))

                product_id = products.add_product(
                    name, sku, price, quantity
                )
                print(f"Product added! ID: {product_id}")

            elif choice == "2":
                display_products()

            elif choice == "3":
                product_id = int(input("Enter product ID: "))
                name = input("Enter new product name: ")
                sku = input("Enter new SKU: ")
                price = float(input("Enter new price: "))

                products.update_product(
                    product_id, name, sku, price
                )
                print("Product updated successfully!")

            elif choice == "4":
                product_id = int(input("Enter product ID: "))
                products.delete_product(product_id)
                print("Product deleted successfully!")

            elif choice == "5":
                product_id = int(input("Enter product ID: "))
                quantity = int(input("Enter restock quantity: "))

                inventory.restock_product(
                    product_id, quantity
                )
                print("Stock updated successfully!")

            elif choice == "6":
                product_id = int(input("Enter product ID: "))
                quantity = int(input("Enter sale quantity: "))

                total = sales.record_sale(
                    product_id, quantity
                )
                print(f"Sale successful! Total: Rs.{total:.2f}")

            elif choice == "7":
                records = sales.view_sales()

                if not records:
                    print("No sales recorded.")
                else:
                    print("\n--- SALES HISTORY ---")

                    for record in records:
                        print(
                            f"Sale ID: {record['id']} | "
                            f"Product: {record['name']} | "
                            f"Quantity: {record['quantity']} | "
                            f"Total: Rs.{record['total']:.2f} | "
                            f"Date: {record['sold_at']}"
                        )

            elif choice == "8":
                stock = inventory.check_stock()

                print("\n--- STOCK DETAILS ---")

                if not stock:
                    print("No products available.")

                for item in stock:
                    print(
                        f"{item['name']} - "
                        f"Available: {item['quantity']}"
                    )

            elif choice == "9":
                items = inventory.low_stock_products()

                print("\n--- LOW STOCK PRODUCTS ---")

                if not items:
                    print("No low-stock products.")

                for item in items:
                    print(
                        f"{item['name']} - "
                        f"Quantity: {item['quantity']}"
                    )

            elif choice == "10":
                report = reports.inventory_summary()

                print("\n--- INVENTORY REPORT ---")
                print("Total Products:", report["product_count"])
                print("Total Units:", report["total_units"])
                print(
                    f"Inventory Value: Rs."
                    f"{report['total_value']:.2f}"
                )
                print("Total Sales:", report["total_sales"])
                print(
                    f"Total Revenue: Rs."
                    f"{report['revenue']:.2f}"
                )

            elif choice == "0":
                print("Thank you for using Inventory Management System!")
                break

            else:
                print("Invalid choice. Please try again.")

        except (ValueError, TypeError) as error:
            print("Input error:", error)

        except Exception:
            logger.exception("Unexpected application error")
            print("Something went wrong. Check logs/app.log")


if __name__ == "__main__":
    main()
