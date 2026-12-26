# Inventory & Stock Control System

## Project Overview

A Python-based Inventory and Stock Control System
designed to manage products, monitor stock levels,
record inventory transactions, and generate reports
using a SQLite database.

The application provides a menu-driven command-line
interface for efficient inventory management.

## Features

- Add, edit and view products
- Deactivate products without deleting records
- Receive and issue stock
- Search by SKU, product name or category
- Generate low stock reports
- Generate daily stock movement summaries
- Export inventory reports to CSV
- Prevent duplicate product SKUs
- Prevent negative stock and invalid quantities
- Validate product prices and reorder levels
- Maintain persistent inventory records

## Technologies Used

- Python 3
- SQLite3
- SQL
- Object-Oriented Programming (OOP)
- CSV File Handling
- Python Unittest
- VS Code
- Git and GitHub

## Project Structure

```text
Inventory_Stock_Control_System/
├── database.py
├── inventory.py
├── reports.py
├── main.py
├── test_inventory.py
├── README.md
├── .gitignore
├── data/
│   └── inventory.db
├── output/
│   └── stock_report.csv
└── screenshots/
```

## How to Run the Project

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Execute the following command:

```bash
python main.py
```

The SQLite database is initialized automatically.
No external Python packages are required.

## Application Menu

1. Add Product
2. Edit Product
3. View Products
4. Deactivate Product
5. Receive Stock
6. Issue Stock
7. Search Products
8. Low Stock Report
9. Daily Movement Summary
10. Export Stock Report to CSV
11. Exit

## Database Management

SQLite is used to store product information
and stock movement transactions.

The system uses primary keys, foreign keys,
SQL constraints, parameterized queries and
database transactions to maintain data integrity.

## Automated Testing

Run the automated tests using:

```bash
python -m unittest test_inventory -v
```

### Test Results

- Total test cases: 11
- Passed: 11
- Failed: 0
- Errors: 0
- Test pass rate: 100%

### Test Coverage

- Product creation
- Product editing
- Product deactivation
- Duplicate SKU prevention
- Stock receiving
- Stock issuing
- Insufficient stock validation
- Inactive product validation
- Invalid price validation
- Invalid quantity validation
- Product search

## Reports

The system supports three reporting features:

- Low Stock Report
- Daily Stock Movement Summary
- CSV Stock Report

The CSV report is generated at:

```text
output/stock_report.csv
```

## Future Enhancements

- Graphical user interface
- User authentication
- Supplier management
- Inventory analytics dashboard
- Barcode integration

## Conclusion

This project demonstrates practical knowledge
of Python programming, OOP, SQL, database
management, exception handling, file handling,
inventory business logic and automated testing.

## Author

Randheer Putta
B.Tech - Computer Science and Engineering