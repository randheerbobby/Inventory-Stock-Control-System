import csv
from datetime import date
from pathlib import Path
from contextlib import closing
from database import get_connection


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"


class Reports:

    def low_stock_report(self):
        with closing(get_connection()) as conn:
            return conn.execute("""
                SELECT sku, name, category,
                       stock, reorder_level
                FROM products
                WHERE stock <= reorder_level
                  AND is_active = 1
                ORDER BY stock, sku
            """).fetchall()

    def daily_movement_summary(self, report_date=None):
        if report_date is None:
            report_date = date.today().isoformat()

        report_date = date.fromisoformat(
            report_date
        ).isoformat()

        with closing(get_connection()) as conn:
            return conn.execute("""
                SELECT
                    m.sku,
                    p.name,
                    SUM(CASE
                        WHEN m.movement_type = 'IN'
                        THEN m.quantity ELSE 0
                    END) AS stock_received,
                    SUM(CASE
                        WHEN m.movement_type = 'OUT'
                        THEN m.quantity ELSE 0
                    END) AS stock_issued,
                    COUNT(*) AS total_movements
                FROM stock_movements m
                JOIN products p ON m.sku = p.sku
                WHERE DATE(m.movement_date) = ?
                GROUP BY m.sku, p.name
                ORDER BY m.sku
            """, (report_date,)).fetchall()

    def export_stock_report(self):
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        file_path = OUTPUT_DIR / "stock_report.csv"

        with closing(get_connection()) as conn:
            products = conn.execute("""
                SELECT sku, name, category,
                       unit_price, stock, reorder_level,
                       CASE
                           WHEN is_active = 1 THEN 'Active'
                           ELSE 'Inactive'
                       END AS status
                FROM products
                ORDER BY sku
            """).fetchall()

        with open(
            file_path, "w", newline="", encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "SKU",
                "Product Name",
                "Category",
                "Unit Price",
                "Available Stock",
                "Reorder Level",
                "Status"
            ])

            for product in products:
                writer.writerow(tuple(product))
        return f"Report exported successfully: {file_path}"