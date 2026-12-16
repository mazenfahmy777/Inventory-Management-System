
import pytest

from app.product import Product
from app.inventory import Inventory
from app.database import get_connection
@pytest.fixture(autouse=True)
def clean_database():
    connection = get_connection()
    connection.execute("DELETE FROM products")
    connection.commit()
    connection.close()

def test_add_product():
    inventory = Inventory()
    product = Product(1, "Laptop", 15000, 10)

    inventory.add_product(product)

    saved_product = inventory.get_product(1)

    assert saved_product.product_id == product.product_id
    assert saved_product.name == product.name
    assert saved_product.price == product.price
    assert saved_product.quantity == product.quantity
    assert len(inventory.get_all_products()) == 1


def test_add_duplicate_product():
    inventory = Inventory()
    product = Product(1, "Laptop", 15000, 10)

    inventory.add_product(product)

    with pytest.raises(ValueError):
        inventory.add_product(product)


def test_remove_product():
    inventory = Inventory()
    product = Product(1, "Laptop", 15000, 10)

    inventory.add_product(product)
    inventory.remove_product(1)

    assert len(inventory.get_all_products()) == 0


def test_search_product():
    inventory = Inventory()

    inventory.add_product(Product(1, "Laptop", 15000, 10))
    inventory.add_product(Product(2, "Mouse", 500, 20))

    result = inventory.search_product("laptop")

    assert len(result) == 1
    assert result[0].name == "Laptop"


def test_update_stock():
    inventory = Inventory()
    product = Product(1, "Laptop", 15000, 10)

    inventory.add_product(product)
    inventory.update_stock(1, 25)

    assert inventory.get_product(1).quantity == 25


def test_negative_stock():
    inventory = Inventory()
    product = Product(1, "Laptop", 15000, 10)

    inventory.add_product(product)

    with pytest.raises(ValueError):
       inventory.update_stock(1, -5)


def test_update_product_price():
    product = Product(1, "Laptop", 15000, 10)

    product.update_price(18000)

    assert product.price == 18000


def test_invalid_product_price():
    product = Product(1, "Laptop", 15000, 10)

    with pytest.raises(ValueError):
        product.update_price(0)




def test_update_product():
    inventory = Inventory()
    product = Product(1, "Laptop", 15000, 10)

    inventory.add_product(product)
    inventory.update_product(1, 18000, 15)

    updated_product = inventory.get_product(1)

    assert updated_product.price == 18000
    assert updated_product.quantity == 15


def test_update_product_invalid_price():
    inventory = Inventory()

    with pytest.raises(ValueError):
        inventory.update_product(1, 0, 10)


def test_update_product_negative_quantity():
    inventory = Inventory()

    with pytest.raises(ValueError):
        inventory.update_product(1, 18000, -5)


def test_update_product_not_found():
    inventory = Inventory()

    with pytest.raises(ValueError, match="Product not found"):
        inventory.update_product(999, 18000, 10)
