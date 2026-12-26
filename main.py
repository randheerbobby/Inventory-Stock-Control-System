import sqlite3
from database import initialize_database
from inventory import Inventory
from reports import Reports


def display_records(records):
    if not records:
        print("\nNo records found.")
        return

    for record in records:
        print("-" * 50)

        for key in record.keys():
            print(f"{key}: {record[key]}")

    print("-" * 50)


def display_menu():
    print("\n" + "=" * 50)
    print("   INVENTORY & STOCK CONTROL SYSTEM")
    print("=" * 50)
    print("1. Add Product")
    print("2. Edit Product")
    print("3. View Products")
    print("4. Deactivate Product")
    print("5. Receive Stock")
    print("6. Issue Stock")
    print("7. Search Products")
    print("8. Low Stock Report")
    print("9. Daily Movement Summary")
    print("10. Export Stock Report to CSV")
    print("11. Exit")
    print("=" * 50)


def main():
    initialize_database()

    inventory = Inventory()
    reports = Reports()

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                sku = input("Enter SKU: ")
                name = input("Enter product name: ")
                category = input("Enter category: ")
                price = float(input("Enter unit price: "))
                reorder = int(input("Enter reorder level: "))

                print(inventory.add_product(
                    sku, name, category, price, reorder
                ))

            elif choice == "2":
                sku = input("Enter SKU: ")
                name = input("Enter new product name: ")
                category = input("Enter new category: ")
                price = float(input("Enter new price: "))
                reorder = int(input("Enter new reorder level: "))

                print(inventory.edit_product(
                    sku, name, category, price, reorder
                ))

            elif choice == "3":
                display_records(inventory.view_products())

            elif choice == "4":
                sku = input("Enter SKU: ")
                confirm = input("Confirm deactivation (y/n): ")

                if confirm.strip().lower() == "y":
                    print(inventory.deactivate_product(sku))
                else:
                    print("Operation cancelled.")

            elif choice == "5":
                sku = input("Enter SKU: ")
                quantity = int(input("Enter received quantity: "))
                reference = input("Enter reference: ")

                print(inventory.receive_stock(
                    sku, quantity, reference
                ))

            elif choice == "6":
                sku = input("Enter SKU: ")
                quantity = int(input("Enter issued quantity: "))
                reference = input("Enter reference: ")

                print(inventory.issue_stock(
                    sku, quantity, reference
                ))

            elif choice == "7":
                keyword = input("Enter SKU, name or category: ")

                display_records(
                    inventory.search_products(keyword)
                )

            elif choice == "8":
                display_records(reports.low_stock_report())

            elif choice == "9":
                report_date = input(
                    "Enter date (YYYY-MM-DD) or press Enter for today: "
                ).strip()

                display_records(
                    reports.daily_movement_summary(
                        report_date or None
                    )
                )

            elif choice == "10":
                print(reports.export_stock_report())

            elif choice == "11":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print(f"Input error: {error}")

        except sqlite3.Error as error:
            print(f"Database error: {error}")

        except OSError as error:
            print(f"File error: {error}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nApplication closed.")
    except (sqlite3.Error, OSError) as error:
        print(f"Startup error: {error}")