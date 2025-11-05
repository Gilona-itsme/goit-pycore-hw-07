"""
Module for managing a simple address book.

Provides classes for contact fields, individual contact records,
and an address book that stores multiple records.
"""


from address_book import AddressBook
from record import Record
from parse_input import parse_input
from handler_commands import add_contact, change_contact, show_phone_user, show_all, add_birthday, show_birthday, birthdays




def main():
    # Creating a new address book

    book = AddressBook()
    print("Welcome to the assistant bot! Type 'Hello' to start or 'Close'/'Exit' to quit.")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye! See you later!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, book))
        elif command == "change":
            print(change_contact(args, book))
        elif command == "phone":
            print(show_phone_user(args, book))
        elif command == "all":
            print(show_all(book))
        elif command == "add-birthday":
            print(add_birthday(args, book))
        elif command == "show-birthday":
            print(show_birthday(args, book))
        elif command == "birthday":
            print(birthdays(args, book))

        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()

# # Creating a record for John
# john_record = Record("John")
# john_record.add_phone("1234567890")
# john_record.add_phone("5555555555")

# # Adding John's record to the address book
# book.add_record(john_record)

# # Creating and adding a new record for Jane
# jane_record = Record("Jane")
# jane_record.add_phone("9876543210")
# book.add_record(jane_record)

# # Printing all records in the book
# for name, record in book.data.items():
#     print(record)

# # Finding and editing the phone number for John
# john = book.find("John")
# john.edit_phone("1234567890", "1112223333")

# print(john)  # Output: Contact name: John, phones: 1112223333; 5555555555

# # Searching for a specific phone number in John's record
# found_phone = john.find_phone("5555555555")
# print(f"{john.name}: {found_phone}")  # Output: 5555555555

# # Deleting Jane's record
# book.delete("Jane")

