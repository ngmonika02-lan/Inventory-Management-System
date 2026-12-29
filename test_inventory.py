
import pytest
import database
import products
import sales


@pytest.fixture(autouse=True)
def setup_database(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DATABASE_PATH",
        str(tmp_path / "test_inventory.db")
    )
    database.init_db()


def test_add_product():
    product_id = products.add_product(
        "Laptop", "LAP001", 45000, 5
    )

    product = products.get_product(product_id)

    assert product["name"] == "Laptop"
    assert product["quantity"] == 5


def test_view_products():
    products.add_product("Mouse", "MOU001", 500, 10)

    result = products.view_products()

    assert len(result) == 1
    assert result[0]["name"] == "Mouse"


def test_record_sale():
    product_id = products.add_product(
        "Keyboard", "KEY001", 1000, 10
    )

    total = sales.record_sale(product_id, 2)
    product = products.get_product(product_id)

    assert total == 2000
    assert product["quantity"] == 8


def test_insufficient_stock():
    product_id = products.add_product(
        "Monitor", "MON001", 8000, 2
    )

    with pytest.raises(ValueError):
        sales.record_sale(product_id, 5)

    product = products.get_product(product_id)
    assert product["quantity"] == 2


def test_duplicate_sku():
    products.add_product("Laptop", "LAP001", 45000, 5)

    with pytest.raises(ValueError):
        products.add_product("Desktop", "LAP001", 50000, 3)
