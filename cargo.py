# 🚚 Cargo Management System - Final Version

import csv
import os

CARGO_FILE = "cargo_data.csv"
USER_FILE = "users.csv"

# ----------------------------------------------
# 📂 Initialize Files
# ----------------------------------------------
def init_files():
    if not os.path.exists(CARGO_FILE):
        with open(CARGO_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Cargo ID", "Name", "Weight(kg)", "Destination", "Status"])

    if not os.path.exists(USER_FILE):
        with open(USER_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Username", "Password"])
            writer.writerow(["admin", "1234"])  # Default admin


# ----------------------------------------------
# 🔐 LOGIN & REGISTRATION SYSTEM
# ----------------------------------------------
def register_user():
    print("\n" + "="*50)
    print("🧑‍💻 Register New Admin")
    print("="*50)
    username = input("Enter new username: ")
    password = input("Enter new password: ")

    with open(USER_FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == username:
                print("⚠️ Username already exists! Try another.\n")
                return

    with open(USER_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([username, password])

    print("✅ Admin registered successfully!\n")


def login():
    print("\n" + "="*50)
    print("🔐 Admin Login")
    print("="*50)
    username = input("Username: ")
    password = input("Password: ")

    with open(USER_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[0] == username and row[1] == password:
                print("✅ Login successful! Welcome,", username, "\n")
                return True

    print("❌ Invalid credentials! Try again.\n")
    return False


# ----------------------------------------------
# 🚛 CARGO MANAGEMENT OPERATIONS
# ----------------------------------------------
def add_cargo():
    print("\n" + "="*50)
    print("➕ Add New Cargo")
    print("="*50)
    cargo_id = input("Cargo ID: ")
    name = input("Cargo Name: ")
    weight = input("Weight (kg): ")
    destination = input("Destination: ")
    status = input("Status (In Transit / Delivered / Pending): ")

    with open(CARGO_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([cargo_id, name, weight, destination, status])
    print("✅ Cargo added successfully!\n")


def view_all():
    print("\n" + "="*50)
    print("📋 All Cargo Records")
    print("="*50)

    with open(CARGO_FILE, "r") as f:
        reader = csv.reader(f)
        data = list(reader)

    if len(data) <= 1:
        print("⚠️ No cargo records found!\n")
        return

    for i, row in enumerate(data[1:], start=1):
        print(f"{i}. ID: {row[0]} | Name: {row[1]} | Weight: {row[2]}kg | Destination: {row[3]} | Status: {row[4]}")
    print()


def search_cargo():
    print("\n" + "="*50)
    print("🔍 Search Cargo")
    print("="*50)
    search_id = input("Enter Cargo ID to search: ")
    found = False

    with open(CARGO_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[0] == search_id:
                print(f"\n✅ Cargo Found:\nID: {row[0]}\nName: {row[1]}\nWeight: {row[2]}kg\nDestination: {row[3]}\nStatus: {row[4]}\n")
                found = True
                break

    if not found:
        print("❌ No cargo found with that ID.\n")


def update_cargo():
    print("\n" + "="*50)
    print("✏️ Update Cargo Status")
    print("="*50)
    update_id = input("Enter Cargo ID: ")
    updated = []
    found = False

    with open(CARGO_FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == update_id:
                print(f"Current Status: {row[4]}")
                new_status = input("Enter New Status: ")
                row[4] = new_status
                found = True
            updated.append(row)

    if found:
        with open(CARGO_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(updated)
        print("✅ Status updated successfully!\n")
    else:
        print("❌ Cargo not found!\n")


def delete_cargo():
    print("\n" + "="*50)
    print("🗑️ Delete Cargo")
    print("="*50)
    delete_id = input("Enter Cargo ID to delete: ")
    updated = []
    found = False

    with open(CARGO_FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == delete_id:
                found = True
            else:
                updated.append(row)

    if found:
        with open(CARGO_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(updated)
        print("✅ Cargo deleted successfully!\n")
    else:
        print("❌ Cargo not found!\n")


# ----------------------------------------------
# 🧭 MENUS
# ----------------------------------------------
def cargo_menu():
    while True:
        print("="*50)
        print("🚚 CARGO MANAGEMENT MENU")
        print("="*50)
        print("1. Add Cargo")
        print("2. View All Cargo")
        print("3. Search Cargo")
        print("4. Update Cargo Status")
        print("5. Delete Cargo")
        print("6. Logout")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_cargo()
        elif choice == "2":
            view_all()
        elif choice == "3":
            search_cargo()
        elif choice == "4":
            update_cargo()
        elif choice == "5":
            delete_cargo()
        elif choice == "6":
            print("🔓 Logged out successfully!\n")
            break
        else:
            print("⚠️ Invalid choice! Try again.\n")


def main():
    init_files()
    while True:
        print("="*50)
        print("🚀 WELCOME TO CARGO MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Login")
        print("2. Register New Admin")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            if login():
                cargo_menu()
        elif choice == "2":
            register_user()
        elif choice == "3":
            print("\n👋 Exiting system... Goodbye!")
            break
        else:
            print("⚠️ Invalid option! Try again.\n")


if __name__ == "__main__":
    main()
