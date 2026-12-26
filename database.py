import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "inventory.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def initialize_database():
    conn = get_connection()

    try:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS products (
                sku TEXT PRIMARY KEY,
                name TEXT NOT NULL
                    CHECK(length(trim(name)) > 0),
                category TEXT NOT NULL,
                unit_price REAL NOT NULL
                    CHECK(unit_price > 0),
                reorder_level INTEGER NOT NULL
                    CHECK(reorder_level >= 0),
                stock INTEGER NOT NULL DEFAULT 0
                    CHECK(stock >= 0),
                is_active INTEGER NOT NULL DEFAULT 1
                    CHECK(is_active IN (0, 1))
            );

            CREATE TABLE IF NOT EXISTS stock_movements (
                movement_id INTEGER PRIMARY KEY AUTOINCREMENT,
                sku TEXT NOT NULL,
                movement_type TEXT NOT NULL
                    CHECK(movement_type IN ('IN', 'OUT')),
                quantity INTEGER NOT NULL
                    CHECK(quantity > 0),
                movement_date TEXT NOT NULL,
                reference TEXT NOT NULL,
                FOREIGN KEY (sku) REFERENCES products(sku)
            );
        """)

        conn.commit()

    finally:
        conn.close()


if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully!")