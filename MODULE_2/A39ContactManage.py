# 🎯 Goal
"""
To build a Contact Manager System — like your phone’s contact list 📱 —
where you can create, view, update, and delete contacts."""

# concept 
"""| Concept             | Use                          |
| ------------------- | ---------------------------- |
| Classes & Objects   | Representing each contact    |
| File I/O (JSON)     | Storing contacts permanently |
| Exception Handling  | Handling invalid inputs      |
| Loops               | Continuous menu              |
| Dictionary Handling | Contact data management      |
"""

# 🧩 Step 1: Plan the Structure
"""
🔹 Class: ContactManager

It will have methods:

add_contact()

view_contacts()

search_contact()

update_contact()

delete_contact()

save_to_file() and load_from_file()"""

import json
import os

class ContactManager:
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = self.load_from_file()

    def load_from_file(self):
        """Load contacts from a JSON file if it exists."""
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return {}
        return {}

    def save_to_file(self):
        """Save contacts to a JSON file."""
        with open(self.filename, "w") as f:
            json.dump(self.contacts, f, indent=4)

    def add_contact(self):
        """Add a new contact."""
        name = input("Enter Name: ").strip().title()
        phone = input("Enter Phone: ").strip()
        email = input("Enter Email: ").strip()
        
        if name in self.contacts:
            print("⚠️ Contact already exists!")
        else:
            self.contacts[name] = {"phone": phone, "email": email}
            self.save_to_file()
            print(f"✅ Contact '{name}' added successfully!")

    def view_contacts(self):
        """View all saved contacts."""
        if not self.contacts:
            print("📭 No contacts available!")
        else:
            print("\n--- 📇 Contact List ---")
            for name, details in self.contacts.items():
                print(f"{name}: {details['phone']} | {details['email']}")
            print("----------------------")

    def search_contact(self):
        """Search contact by name."""
        name = input("Enter Name to Search: ").strip().title()
        if name in self.contacts:
            print(f"🔍 Found: {name} → {self.contacts[name]}")
        else:
            print("❌ Contact not found!")

    def update_contact(self):
        """Update an existing contact."""
        name = input("Enter Name to Update: ").strip().title()
        if name in self.contacts:
            phone = input("Enter New Phone: ").strip()
            email = input("Enter New Email: ").strip()
            self.contacts[name] = {"phone": phone, "email": email}
            self.save_to_file()
            print(f"✏️ Contact '{name}' updated successfully!")
        else:
            print("❌ Contact not found!")

    def delete_contact(self):
        """Delete a contact."""
        name = input("Enter Name to Delete: ").strip().title()
        if name in self.contacts:
            del self.contacts[name]
            self.save_to_file()
            print(f"🗑️ Contact '{name}' deleted successfully!")
        else:
            print("❌ Contact not found!")

def main():
    manager = ContactManager()
    
    while True:
        print("\n===== 📇 CONTACT MANAGER =====")
        print("1️⃣ Add Contact")
        print("2️⃣ View All Contacts")
        print("3️⃣ Search Contact")
        print("4️⃣ Update Contact")
        print("5️⃣ Delete Contact")
        print("6️⃣ Exit")

        choice = input("👉 Enter your choice: ")

        if choice == "1":
            manager.add_contact()
        elif choice == "2":
            manager.view_contacts()
        elif choice == "3":
            manager.search_contact()
        elif choice == "4":
            manager.update_contact()
        elif choice == "5":
            manager.delete_contact()
        elif choice == "6":
            print("👋 Exiting Contact Manager. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice, try again.")


if __name__ == "__main__":
    main()
