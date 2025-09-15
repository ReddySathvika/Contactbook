import json
import os

CONTACTS_FILE = "contacts.json"

def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as f:
            return json.load(f)
    return []

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("✅ Contact added!\n")

def view_contacts(contacts):
    if not contacts:
        print("\nNo contacts found.\n")
        return
    print("\n📖 Contact List:")
    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c['name']} | {c['phone']} | {c['email']}")
    print()

def search_contact(contacts):
    keyword = input("Enter name to search: ").lower()
    found = [c for c in contacts if keyword in c["name"].lower()]
    if found:
        print("\n🔎 Search Results:")
        for c in found:
            print(f"{c['name']} | {c['phone']} | {c['email']}")
    else:
        print("⚠️ No contact found.\n")

def delete_contact(contacts):
    view_contacts(contacts)
    try:
        idx = int(input("Enter contact number to delete: ")) - 1
        removed = contacts.pop(idx)
        save_contacts(contacts)
        print(f"🗑️ Deleted {removed['name']}\n")
    except (IndexError, ValueError):
        print("⚠️ Invalid choice.\n")

def main():
    contacts = load_contacts()
    while True:
        print("📌 Contact Book Menu")
        print("1. View Contacts")
        print("2. Add Contact")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose option: ")
        if choice == "1":
            view_contacts(contacts)
        elif choice == "2":
            add_contact(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid option.\n")

if __name__ == "__main__":
    main()
