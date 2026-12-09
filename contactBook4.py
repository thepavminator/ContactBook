import json

contacts = {}

def load_contacts(file_path='contactProject/contacts.json'):
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}   
    except json.JSONDecodeError:
        print("Error: Corrupted JSON File!")
        return {}

def create_contact():
    add_contact = input('Add a contact name: ')
    add_number = input('Enter their phone number (no spaces or dashes): ')
    add_contact = normalize_name(add_contact)
    
    if not add_contact:
        print('Enter valid input!')
        return
    if add_contact in contacts:
        print("Contact already in contacts.")
        return
    if is_valid_phone_number(add_number):
        print('Valid number')
    else:
        print('Not a valid phone number')
        return
    if is_duplicate_phone(add_number, None):
        print("Phone number already in contacts.")
        return
    
    contacts[add_contact] = add_number
    save_contacts()
    
def delete_contact():
    user_delete = input('Who would you like to remove? ')
    user_delete = normalize_name(user_delete)
    if user_delete in contacts:
        contacts.pop(user_delete)
        save_contacts()
    else:
        print('No contact found')
    return

def save_contacts(file_path='contactProject/contacts.json'):
    with open(file_path, 'w') as file:
        json.dump(contacts, file, indent=4)

def phone_book():
    if not contacts:
        print("Your contact book is empty")
    else:
        print(contacts)

def search_contact():
    search = input('Who would you like to find? ')
    search = normalize_name(search)
    if search in contacts:
        print(f"Contact: {search}")
        print(f"Phone: {contacts.get(search)}")
    else:
        print("Contact does not exist")

def update_contact():
    update = input('Which contact would you like to update? ')
    update = normalize_name(update)
    if update in contacts:
        phone_num = input('What is the new phone number? ')
        if is_valid_phone_number(phone_num):
            if is_duplicate_phone(phone_num, update):
                print('There is a duplicate!')
                return
            else:
                contacts[update] = phone_num
                save_contacts()
                print("Contact updated successfully.")
        else:
            print('Enter a valid number')
            return

    else:
        print("Contact does not exist")

def normalize_name(name):
    name = name.strip().lower()
    name = name.split()
    name = " ".join(name)
    return name

def is_valid_phone_number(phone_number):
    return len(phone_number) == 10 and phone_number.isdigit()

def is_duplicate_phone(phone_number, current_contact):
    for name, number in contacts.items():
        if number == phone_number and name != current_contact:
            return True
        
    return False
        

def main():
    global contacts
    contacts = load_contacts()
    while True:
        print("\nCONTACT BOOK")
        print("1. Add contact")
        print("2. Delete contact")
        print("3. View contacts")
        print("4. Search contact")
        print("5. Update contact")
        print("6. Exit")
        
        choice = input("Choose an option: ").strip()

        if choice == "1":
            create_contact()
            
        elif choice == "2":
            delete_contact()

        elif choice == "3":
            phone_book()

        elif choice == "4":
            search_contact()

        elif choice == "5":
            update_contact()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print('Invalid input')
    
if __name__ == "__main__":
    main()