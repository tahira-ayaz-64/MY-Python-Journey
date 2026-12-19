
import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    """Load contacts from the JSON file."""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            contacts = json.load(file)

        if not isinstance(contacts, list):
            print("Warning: Invalid contact data. Starting with an empty list.")
            return []

        valid_contacts = []

        for contact in contacts:
            if (
                isinstance(contact, dict)
                and isinstance(contact.get("name"), str)
                and isinstance(contact.get("phone"), str)
                and isinstance(contact.get("email"), str)
            ):
                valid_contacts.append(contact)

        if len(valid_contacts) != len(contacts):
            print("Warning: Some invalid contacts were skipped.")

        return valid_contacts

    except FileNotFoundError:
        print("No previous contacts found. Starting a new contact book.")
        return []

    except json.JSONDecodeError:
        print("Warning: Contacts file is empty or damaged.")
        return []

    except OSError as error:
        print("Could not read contacts file:", error)
        return []


def save_contacts(contacts):
    """Save contacts to the JSON file."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(contacts, file, indent=4)

        print("Contacts saved successfully!")
        return True

    except (OSError, TypeError) as error:
        print("Could not save contacts:", error)
        return False


def add_contact(contacts):
    """Add a new contact."""
    name = input("Enter name: ").strip()
    phone = input("Enter phone (11 digits): ").strip()
    email = input("Enter email: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    if not phone.isdigit() or len(phone) != 11:
        print("Phone must contain exactly 11 digits!")
        return

    if "@" not in email or "." not in email:
        print("Please enter a valid email!")
        return

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("Contact name already exists!")
            return

        if contact["phone"] == phone:
            print("Phone number already exists!")
            return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    print("Contact added successfully!")
    save_contacts(contacts)


def list_contacts(contacts):
    """Display all contacts."""
    if not contacts:
        print("No contacts found!")
        return

    print("\n--- Contact List ---")

    for contact in contacts:
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])
        print("--------------------")


def find_contact(contacts):
    """Search for a contact by name."""
    name = input("Enter name to search: ").strip()

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("\nContact found!")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            return

    print("Contact not found!")


def delete_contact(contacts):
    """Delete a contact after confirmation."""
    name = input("Enter name to delete: ").strip()

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("Name:", contact["name"])
            confirm = input("Are you sure? (yes/no): ").strip().lower()

            if confirm == "yes":
                contacts.remove(contact)
                print("Contact deleted successfully!")
                save_contacts(contacts)
            else:
                print("Deletion cancelled!")

            return

    print("Contact not found!")


def main():
    """Run the contact book application."""
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            list_contacts(contacts)

        elif choice == "3":
            find_contact(contacts)

        elif choice == "4":
            delete_contact(contacts)

        elif choice == "5":
            save_contacts(contacts)
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Please enter 1 to 5.")


if __name__ == "__main__":
    main()
