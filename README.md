# Inventory Management System

A Python-based Inventory Management System designed to manage products, track stock levels, record sales, and generate inventory reports. The application uses SQLite for database storage and follows a modular programming structure.

## Features

- **Product Management:** Add, view, update, and delete products.
- **Stock Management:** Track product quantities and update stock through restocking.
- **Sales Management:** Record sales and automatically update available stock.
- **Low Stock Monitoring:** Identify products with low inventory.
- **Inventory Reports:** View total products, available units, inventory value, and sales revenue.
- **Database Storage:** Store product and sales information using SQLite.
- **Error Handling:** Handle invalid inputs and application errors.
- **Logging:** Maintain application activity and error logs.
- **Testing:** Verify important application functions using Pytest.

## Technologies Used

- Python
- SQLite
- SQL
- Pytest
- Logging Module

## Project Structure

```text
Inventory-Management-System/
│
├── main.py
├── database.py
├── logger.py
├── products.py
├── inventory.py
├── sales.py
├── reports.py
│
├── data/
├── logs/
│
├── tests/
│   └── test_inventory.py
│
├── requirements.txt
└── .gitignore
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/ngmonika02-lan/Inventory-Management-System.git
```

**2. Navigate to the project folder**

```bash
cd Inventory-Management-System
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python main.py
```

The SQLite database and required tables are created automatically when the application starts.

## Application Menu

```text
========== INVENTORY MANAGEMENT SYSTEM ==========

1. Add Product
2. View Products
3. Update Product
4. Delete Product
5. Restock Product
6. Record Sale
7. View Sales
8. Check Stock
9. Low Stock Products
10. Inventory Report
0. Exit

=================================================
```

## Database Design

The application uses two SQLite tables.

**Products Table**

| Column | Description |
|---|---|
| id | Unique product ID |
| name | Product name |
| sku | Unique product code |
| price | Product price |
| quantity | Available stock |

**Sales Table**

| Column | Description |
|---|---|
| id | Unique sales ID |
| product_id | Related product ID |
| quantity | Quantity sold |
| unit_price | Price per unit |
| total | Total sale amount |
| sold_at | Sale date and time |

## Running Tests

Run the following command:

```bash
python -m pytest -v
```

The test suite checks product creation, product listing, sales recording, insufficient stock handling, and duplicate SKU validation.

## Learning Outcomes

Through this project, I practiced:

- Organizing Python applications into separate modules.
- Working with functions and dictionaries.
- Connecting Python applications with SQLite databases.
- Performing CRUD operations using SQL.
- Implementing exception handling and logging.
- Writing automated tests using Pytest.
- Building a practical command-line application.

## Future Improvements

- Add a graphical user interface.
- Generate downloadable sales reports.
- Add user authentication.
-
