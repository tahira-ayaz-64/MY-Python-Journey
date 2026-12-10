
def add_contact(contacts, name, phone, email):
    """Add a contact after validating its information."""

    name = name.strip()
    phone = phone.strip()
    email = email.strip()

    if not name:
        return False

    if not phone.isdigit() or len(phone) != 11:
        return False

    if "@" not in email or "." not in email:
        return False

    for contact in contacts:
        if contact["phone"] == phone:
            return False

        if contact["name"].lower() == name.lower():
            return False

    new_contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(new_contact)
    return True


def list_contacts(contacts):
    """Return all contacts from the contact list."""
    return contacts


def find_contact(contacts, search_name):
    """Find a contact by name and return its details."""

    for contact in contacts:
        if contact["name"].lower() == search_name.strip().lower():
            return contact

    return None


def delete_contact(contacts, search_name):
    """Delete a contact by name after confirmation."""

    contact = find_contact(contacts, search_name)

    if contact is not None:
        confirmation = input(
            f"Are you sure you want to delete {contact['name']}? (yes/no): "
        )

        if confirmation.strip().lower() == "yes":
            contacts.remove(contact)
            return True

        return False

    return False


def test_functions():
    """Test contact book functions using assertions."""

    test_contacts = []

    # Add contact tests
    assert add_contact(
        test_contacts, "Sara", "03001234567", "sara@gmail.com"
    ) == True

    assert add_contact(
        test_contacts, "Ali", "03009876543", "ali@gmail.com"
    ) == True

    # Duplicate checking
    assert add_contact(
        test_contacts, "Sara", "03001111111", "new@gmail.com"
    ) == False

    assert add_contact(
        test_contacts, "Ahmed", "03001234567", "ahmed@gmail.com"
    ) == False

    # Input validation
    assert add_contact(
        test_contacts, "", "03001111111", "test@gmail.com"
    ) == False

    assert add_contact(
        test_contacts, "Ahmed", "12345", "ahmed@gmail.com"
    ) == False

    assert add_contact(
        test_contacts, "Ahmed", "03001111111", "invalid-email"
    ) == False

    # Find tests
    assert find_contact(test_contacts, "Sara") is not None
    assert find_contact(test_contacts, "Unknown") is None

    # List test
    assert len(list_contacts(test_contacts)) == 2

    # Delete function test is handled separately
    # because it asks for user confirmation.

    print("All tests passed!")


def main():
    """Run the contact book menu."""

    contacts = []

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")

            if add_contact(contacts, name, phone, email):
                print("Contact added successfully!")
            else:
                print("Invalid details or duplicate contact!")

        elif choice == "2":
            all_contacts = list_contacts(contacts)

            if not all_contacts:
                print("No contacts found.")
            else:
                print("\n--- Contact List ---")

                for contact in all_contacts:
                    print("\nName:", contact["name"])
                    print("Phone:", contact["phone"])
                    print("Email:", contact["email"])

        elif choice == "3":
            search_name = input("Enter name to search: ")
            result = find_contact(contacts, search_name)

            if result:
                print("\nContact found!")
                print("Name:", result["name"])
                print("Phone:", result["phone"])
                print("Email:", result["email"])
            else:
                print("Contact not found.")

        elif choice == "4":
            search_name = input("Enter name to delete: ")

            if delete_contact(contacts, search_name):
                print("Contact deleted successfully!")
            else:
                print("Contact was not deleted.")

        elif choice == "5":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    test_functions()
    main()
