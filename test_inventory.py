import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

import database
from inventory import Inventory


class TestInventory(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.db_patch = patch.object(
            database,
            "DB_PATH",
            Path(self.temp_dir.name) / "test.db"
        )

        self.db_patch.start()
        self.addCleanup(self.db_patch.stop)

        database.initialize_database()
        self.inventory = Inventory()

        self.inventory.add_product(
            "P001", "Laptop", "Electronics", 45000, 5
        )

    def test_add_product(self):
        products = self.inventory.view_products()
        self.assertEqual(len(products), 1)
        self.assertEqual(products[0]["sku"], "P001")

    def test_duplicate_sku(self):
        with self.assertRaises(ValueError):
            self.inventory.add_product(
                "P001", "Mobile", "Electronics", 20000, 5
            )

    def test_invalid_price(self):
        with self.assertRaises(ValueError):
            self.inventory.add_product(
                "P002", "Mouse", "Electronics", -100, 5
            )

    def test_edit_product(self):
        self.inventory.edit_product(
            "P001", "Laptop", "Electronics", 48000, 5
        )
        product = self.inventory.view_products()[0]
        self.assertEqual(product["unit_price"], 48000)

    def test_receive_stock(self):
        self.inventory.receive_stock("P001", 10, "REF001")
        product = self.inventory.view_products()[0]
        self.assertEqual(product["stock"], 10)

    def test_issue_stock(self):
        self.inventory.receive_stock("P001", 10, "REF001")
        self.inventory.issue_stock("P001", 4, "REF002")
        product = self.inventory.view_products()[0]
        self.assertEqual(product["stock"], 6)

    def test_insufficient_stock(self):
        with self.assertRaises(ValueError):
            self.inventory.issue_stock("P001", 100, "REF003")

        product = self.inventory.view_products()[0]
        self.assertEqual(product["stock"], 0)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            self.inventory.receive_stock("P001", -5, "REF004")

    def test_search_product(self):
        results = self.inventory.search_products("Laptop")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["sku"], "P001")

    def test_deactivate_product(self):
        self.inventory.deactivate_product("P001")
        product = self.inventory.view_products()[0]
        self.assertEqual(product["is_active"], 0)

    def test_inactive_product_stock(self):
        self.inventory.deactivate_product("P001")

        with self.assertRaises(ValueError):
            self.inventory.receive_stock("P001", 10, "REF005")


if __name__ == "__main__":
    unittest.main(verbosity=2)