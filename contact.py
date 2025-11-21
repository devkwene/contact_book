import json
import os
import csv

DB_FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(DB_FILE):
        return []
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_contacts(contacts):
    with open(DB_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

# ------------------- MAIN FEATURES ------------------- #

def add_contact():
    contacts = load_contacts()

    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    group = input("Group (Family/Friends/Work/Other): ").strip().title()

    if not group:
        group = "Other"

    new_contact = {
        "id": len(contacts) + 1,
        "name": name,
        "phone": phone,
        "email": email,
        "group": group,
        "favorite": False
    }

    contacts.append(new_contact)
    save_contacts(contacts)
    print("\n✔ Contact added successfully!\n")

def view_contacts(show_all=True):
    contacts = load_contacts()

    if not contacts:
        print("\nNo contacts found.\n")
        return

    print("\n=== CONTACT LIST ===")
    for c in contacts:
        if show_all or c["favorite"]:
            star = "⭐" if c["favorite"] else ""
            print(f"[{c['id']}] {c['name']} {star}")
            print(f"   Phone: {c['phone']}")
            print(f"   Email: {c['email']}")
            print(f"   Group: {c['group']}")
            print("------------------------")

def search_contacts():
    contacts = load_contacts()
    query = input("\nSearch by name/phone/email: ").lower()

    results = [
        c for c in contacts
        if query in c["name"].lower()
        or query in c["phone"]
        or query in c["email"].lower()
    ]

    if not results:
        print("\nNo contacts match your search.\n")
        return

    print("\n=== SEARCH RESULTS ===")
    for c in results:
        star = "⭐" if c["favorite"] else ""
        print(f"[{c['id']}] {c['name']} {star}")
        print(f"   Phone: {c['phone']}")
        print(f"   Email: {c['email']}")
        print(f"   Group: {c['group']}")
        print("------------------------")

def delete_contact():
    contacts = load_contacts()

    try:
        contact_id = int(input("Enter contact ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    updated = [c for c in contacts if c["id"] != contact_id]

    if len(updated) == len(contacts):
        print("\nNo contact with that ID.\n")
        return

    # Reassign IDs
    for i, c in enumerate(updated):
        c["id"] = i + 1

    save_contacts(updated)
    print("\n✔ Contact deleted.\n")

def edit_contact():
    contacts = load_contacts()

    try:
        contact_id = int(input("Enter contact ID to edit: "))
    except ValueError:
        print("Invalid ID.")
        return

    for c in contacts:
        if c["id"] == contact_id:
            print("\nLeave field empty to keep current value.\n")

            new_name = input(f"Name ({c['name']}): ").strip()
            new_phone = input(f"Phone ({c['phone']}): ").strip()
            new_email = input(f"Email ({c['email']}): ").strip()
            new_group = input(f"Group ({c['group']}): ").strip().title()

            if new_name: c["name"] = new_name
            if new_phone: c["phone"] = new_phone
            if new_email: c["email"] = new_email
            if new_group: c["group"] = new_group

            save_contacts(contacts)
            print("\n✔ Contact updated.\n")
            return

    print("No contact with that ID.")

def toggle_favorite():
    contacts = load_contacts()

    try:
        contact_id = int(input("Enter contact ID to star/unstar: "))
    except ValueError:
        print("Invalid ID.")
        return

    for c in contacts:
        if c["id"] == contact_id:
            c["favorite"] = not c["favorite"]
            save_contacts(contacts)
            print("\n✔ Updated favorite status.\n")
            return

    print("No contact with that ID.")

def export_csv():
    contacts = load_contacts()

    with open("contacts_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Phone", "Email", "Group", "Favorite"])
        for c in contacts:
            writer.writerow([c["id"], c["name"], c["phone"], c["email"], c["group"], c["favorite"]])

    print("\n✔ Contacts exported to contacts_export.csv\n")

# ------------------- MAIN APP ------------------- #

def main():
    print("📇 ADVANCED PYTHON CONTACT BOOK 📇")

    while True:
        print("\nMenu:")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. View Favorites")
        print("4. Search Contacts")
        print("5. Edit Contact")
        print("6. Delete Contact")
        print("7. Star/Unstar Contact")
        print("8. Export to CSV")
        print("9. Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            print("\n⭐ FAVORITE CONTACTS ⭐")
            view_contacts(show_all=False)
        elif choice == "4":
            search_contacts()
        elif choice == "5":
            edit_contact()
        elif choice == "6":
            delete_contact()
        elif choice == "7":
            toggle_favorite()
        elif choice == "8":
            export_csv()
        elif choice == "9":
            print("\nGoodbye!\n")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
