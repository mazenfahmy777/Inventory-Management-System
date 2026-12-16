
import sqlite3

from app.database import get_connection
from app.product import Product


class Inventory:

    def __init__(self):
        pass

    def add_product(self, product):
        connection = get_connection()

        try:
            connection.execute(
                """
                INSERT INTO products
                (product_id, name, price, quantity)
                VALUES (?, ?, ?, ?)
                """,
                (product.product_id, product.name,
                 product.price, product.quantity)
            )
            connection.commit()

        except sqlite3.IntegrityError:
            raise ValueError("Product already exists")

        finally:
            connection.close()

    def remove_product(self, product_id):
        connection = get_connection()

        cursor = connection.execute(
            "DELETE FROM products WHERE product_id = ?",
            (product_id,)
        )

        connection.commit()
        connection.close()

        if cursor.rowcount == 0:
            raise ValueError("Product not found")

    def get_product(self, product_id):
        connection = get_connection()

        row = connection.execute(
            "SELECT * FROM products WHERE product_id = ?",
            (product_id,)
        ).fetchone()

        connection.close()

        if row is None:
            raise ValueError("Product not found")

        return Product(row["product_id"], row["name"],
                       row["price"], row["quantity"])

    def get_all_products(self):
        connection = get_connection()

        rows = connection.execute(
            "SELECT * FROM products"
        ).fetchall()

        connection.close()

        return [
            Product(row["product_id"], row["name"],
                    row["price"], row["quantity"])
            for row in rows
        ]

    def search_product(self, name):
        connection = get_connection()

        rows = connection.execute(
            "SELECT * FROM products WHERE LOWER(name) LIKE ?",
            (f"%{name.lower()}%",)
        ).fetchall()

        connection.close()

        return [
            Product(row["product_id"], row["name"],
                    row["price"], row["quantity"])
            for row in rows
        ]

    def update_stock(self, product_id, quantity):
        product = self.get_product(product_id)
        product.update_quantity(quantity)

        connection = get_connection()

        connection.execute(
            "UPDATE products SET quantity = ? WHERE product_id = ?",
            (quantity, product_id)
        )

        connection.commit()
        connection.close()


    
    def update_product(self, product_id, price, quantity):
        if price <= 0:
            raise ValueError("Price must be greater than zero")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        connection = get_connection()

        cursor = connection.execute(
            """
            UPDATE products
            SET price = ?, quantity = ?
            WHERE product_id = ?
            """,
            (price, quantity, product_id)
        )

        connection.commit()
        connection.close()

        if cursor.rowcount == 0:
            raise ValueError("Product not found")
