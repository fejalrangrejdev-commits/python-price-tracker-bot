import csv
import os
import shutil


def clean_price(myfile):
    product_dict = {}

    # Check if file exists to prevent crashing
    if not os.path.exists(myfile):
        return product_dict

    with open(myfile, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        try:
            next(reader, None)  # skip header
        except StopIteration:
            return product_dict  # handle empty file

        for r in reader:
            if len(r) < 2:
                continue
            title = r[0]
            # Strip the currency symbol safely
            price = float(r[1].removeprefix("£").strip())
            product_dict[title] = price

    return product_dict


def compare_prices():
    # If old file doesn't exist, this is the first run
    if not os.path.exists("old_products.csv"):
        print("First run detected. Saving initial product baseline...")
        shutil.copy("products.csv", "old_products.csv")
        return

    old_price = clean_price("old_products.csv")
    new_price = clean_price("products.csv")

    changes_found = False

    print("\n--- Price Change Report ---")
    for book, new_value in new_price.items():
        old_value = old_price.get(book)

        if old_value is None:
            print(f"[NEW] {book} - Added at £{new_value}")
            changes_found = True
        elif new_value > old_value:
            print(f"[INCREASE] {book}: £{old_value} -> £{new_value}")
            changes_found = True
        elif new_value < old_value:
            print(f"[DROP] {book}: £{old_value} -> £{new_value}")
            changes_found = True

    # Update history baseline
    if changes_found:
        shutil.copy("products.csv", "old_products.csv")
