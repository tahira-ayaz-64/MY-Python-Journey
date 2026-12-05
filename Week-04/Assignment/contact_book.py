# ===== CONTACT BOOK =====

# List of dictionaries (in-memory storage)
contacts = [
    {"name": "Sara", "phone": "03001234567", "email": "sara@gmail.com"},
    {"name": "Ali", "phone": "03111234567", "email": "ali@gmail.com"},
]


def get_input(message):
    """Keeps asking until the user enters something (not empty)."""
    value = input(message).strip()
    while not value:
        print("This field cannot be empty!")
        value = input(message).strip()
    return value


def show_contact(contact, number=None):
    """Displays one contact in a neat format."""
    if number:
        print(f"{number}. Name : {contact['name']}")
    else:
        print(f"Name : {contact['name']}")
    print(f"   Phone: {contact['phone']}")
    print(f"   Email: {contact['email']}")
    print("------------------------")


def add_contact():
    name = get_input("Enter name: ")

    # Duplicate check
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("\nContact already exists!")
            return

    phone = get_input("Enter phone: ")
    email = get_input("Enter email: ")

    contacts.append({"name": name, "phone": phone, "email": email})
    print("\nContact added successfully!")


def list_contacts():
    if not contacts:
        print("\nNo contacts available!")
    else:
        print("\n===== ALL CONTACTS =====")
        for i, contact in enumerate(contacts, 1):
            show_contact(contact, i)
        print("Total contacts:", len(contacts))

    input("\nPress Enter to continue...")


def search_contact():
    search_name = input("Enter name to search: ").strip().lower()

    for contact in contacts:
        if contact["name"].lower() == search_name:
            print("\nContact Found!")
            show_contact(contact)
            return

    print("\nContact not found!")


def delete_contact():
    delete_name = input("Enter name to delete: ").strip().lower()

    for contact in contacts:
        if contact["name"].lower() == delete_name:
            confirm = input(f"Delete {contact['name']}? (y/n): ").strip().lower()
            if confirm == "y":
                contacts.remove(contact)
                print("\nContact deleted successfully!")
            else:
                print("\nDeletion cancelled.")
            return

    print("\nContact not found!")


def main():
    while True:
        print("\n===== CONTACT BOOK MENU =====")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            list_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("\nThank you for using Contact Book!")
            break
        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()