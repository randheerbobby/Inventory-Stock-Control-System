from contextlib import closing
from datetime import datetime
from math import isfinite
from database import get_connection


class Inventory:

    def validate_product(self, name, category, price, reorder_level):
        if not name.strip() or not category.strip():
            raise ValueError("Name and category cannot be empty.")

        if not isfinite(price) or price <= 0:
            raise ValueError("Price must be greater than zero.")

        if type(reorder_level) is not int or reorder_level < 0:
            raise ValueError("Invalid reorder level.")

    def add_product(self, sku, name, category, price, reorder_level):
        sku = sku.strip().upper()

        if not sku:
            raise ValueError("SKU cannot be empty.")

        self.validate_product(name, category, price, reorder_level)

        with closing(get_connection()) as conn, conn:
            existing = conn.execute(
                "SELECT sku FROM products WHERE sku = ?",
                (sku,)
            ).fetchone()

            if existing:
                raise ValueError("Product SKU already exists.")

            conn.execute("""
                INSERT INTO products
                (sku, name, category, unit_price, reorder_level)
                VALUES (?, ?, ?, ?, ?)
            """, (sku, name.strip(), category.strip(),
                  price, reorder_level))

        return "Product added successfully!"

    def view_products(self):
        with closing(get_connection()) as conn:
            return conn.execute(
                "SELECT * FROM products ORDER BY sku"
            ).fetchall()

    def edit_product(self, sku, name, category, price, reorder_level):
        self.validate_product(name, category, price, reorder_level)

        with closing(get_connection()) as conn, conn:
            result = conn.execute("""
                UPDATE products
                SET name = ?, category = ?,
                    unit_price = ?, reorder_level = ?
                WHERE sku = ? AND is_active = 1
            """, (name.strip(), category.strip(), price,
                  reorder_level, sku.strip().upper()))

            if result.rowcount == 0:
                raise ValueError("Active product not found.")

        return "Product updated successfully!"

    def deactivate_product(self, sku):
        with closing(get_connection()) as conn, conn:
            result = conn.execute("""
                UPDATE products
                SET is_active = 0
                WHERE sku = ? AND is_active = 1
            """, (sku.strip().upper(),))

            if result.rowcount == 0:
                raise ValueError("Active product not found.")

        return "Product deactivated successfully!"

    def stock_movement(self, sku, quantity, movement_type, reference):
        sku = sku.strip().upper()

        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        if movement_type not in ("IN", "OUT"):
            raise ValueError("Invalid movement type.")

        if not reference.strip():
            raise ValueError("Reference cannot be empty.")

        with closing(get_connection()) as conn, conn:
            conn.execute("BEGIN IMMEDIATE")

            product = conn.execute("""
                SELECT * FROM products
                WHERE sku = ? AND is_active = 1
            """, (sku,)).fetchone()

            if not product:
                raise ValueError("Active product not found.")

            current_stock = product["stock"]

            if movement_type == "IN":
                new_stock = current_stock + quantity
            else:
                if quantity > current_stock:
                    raise ValueError("Insufficient stock.")

                new_stock = current_stock - quantity

            conn.execute("""
                UPDATE products
                SET stock = ?
                WHERE sku = ?
            """, (new_stock, sku))

            conn.execute("""
                INSERT INTO stock_movements
                (sku, movement_type, quantity,
                 movement_date, reference)
                VALUES (?, ?, ?, ?, ?)
            """, (
                sku,
                movement_type,
                quantity,
                datetime.now().isoformat(timespec="seconds"),
                reference.strip()
            ))

        return f"Stock updated! Available stock: {new_stock}"

    def receive_stock(self, sku, quantity, reference):
        return self.stock_movement(
            sku, quantity, "IN", reference
        )

    def issue_stock(self, sku, quantity, reference):
        return self.stock_movement(
            sku, quantity, "OUT", reference
        )

    def search_products(self, keyword):
        keyword = f"%{keyword.strip()}%"

        with closing(get_connection()) as conn:
            return conn.execute("""
                SELECT * FROM products
                WHERE sku LIKE ?
                   OR name LIKE ?
                   OR category LIKE ?
                ORDER BY sku
            """, (keyword, keyword, keyword)).fetchall()