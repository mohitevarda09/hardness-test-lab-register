"""Hardness Test Lab Register: stores Test ID, material, method and value."""
import csv
import os

FILE = "hardness_records.csv"
FIELDS = ["test_id", "material", "method", "value"]
METHODS = ["Brinell", "Rockwell", "Vickers"]


def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE, newline="") as f:
        return list(csv.DictReader(f))


def save(records):
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)


def find(records, test_id):
    return next((r for r in records if r["test_id"].lower() == test_id.lower()), None)


def add(records):
    test_id = input("Test ID: ").strip()
    if not test_id or find(records, test_id):
        print("Error: Test ID is empty or already exists.")
        return
    material = input("Material: ").strip()
    method = input("Method (Brinell/Rockwell/Vickers): ").strip().title()
    if not material or method not in METHODS:
        print("Error: invalid material or method.")
        return
    try:
        value = float(input("Hardness value: "))
        if not 0 < value < float("inf"):
            raise ValueError
    except ValueError:
        print("Error: value must be a positive number.")
        return
    records.append(dict(zip(FIELDS, [test_id, material, method, str(value)])))
    save(records)
    print("Record saved.")


def show(rows):
    if not rows:
        print("No records found.")
        return
    print(f"{'Test ID':<10}{'Material':<18}{'Method':<10}{'Value':>8}")
    for r in rows:
        print(f"{r['test_id']:<10}{r['material']:<18}{r['method']:<10}{r['value']:>8}")


def main():
    records = load()
    while True:
        print("\n1.Add  2.View  3.Search  4.Delete  5.Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add(records)
        elif choice == "2":
            show(records)
        elif choice == "3":
            r = find(records, input("Test ID: ").strip())
            show([r] if r else [])
        elif choice == "4":
            r = find(records, input("Test ID: ").strip())
            if r:
                records.remove(r)
                save(records)
                print("Record deleted.")
            else:
                print("No records found.")
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
