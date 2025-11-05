from decorators import input_error
from address_book import AddressBook
from record import Record
from datetime import datetime, timedelta
from constants import DATE_FORMAT, NOT_FOUND_MESSAGE
from phone import Phone


@input_error 
def add_contact(args, book: AddressBook):
    """Add a contact or add phone to existing contact."""
    if len(args) != 2:
        # raise an exception so the decorator can catch and format a message
        raise ValueError("Invalid input. Use: Add [name] [phone]")
    name, phone = args
    name = name.capitalize()
    try:
        phone_obj = Phone(phone)
    except ValueError as e: 
        raise ValueError(f"Invalid phone number: {e}")
    record = book.find(name)
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = f"Contact '{name}' added."
    else:
        message = f"Contact '{name}' updated."
    if phone:
        record.add_phone(phone_obj.value)
    return message


@input_error 
def change_contact(args, book: AddressBook):
    """Change an existing phone number for a contact."""
    if len(args) != 3:
        raise ValueError("Invalid input. Use: Change [name] [old_number] [new_phone]")
    name, old_number, new_phone = args
    name = name.capitalize()
    record = book.find(name)
    if record is None:
        return NOT_FOUND_MESSAGE
    record.edit_phone(old_number, new_phone)
    return f"Contact '{name}' updated."


@input_error
def show_phone_user(args, book: AddressBook):
    """Show phone(s) of a given contact."""
    if len(args) != 1:
        raise IndexError("Invalid input. Use: Phone [name]")
    name = args[0].capitalize()
    record = book.find(name)
    if record is None:
        return NOT_FOUND_MESSAGE
    # Return all phones as a comma-separated string
    phones = ", ".join(p.value for p in record.phones) if record.phones else "No phones"
    return f"{name}'s phone number(s): {phones}"


def show_all(book: AddressBook):
    """Show all contacts in the address book."""
    if not book.data:
        return ("No contacts found.")
    result = []
    for record in book.data.values():
        result.append(str(record))
    return "\n".join(result)


@input_error
def add_birthday(args, book: AddressBook):
    """Add birthday to an existing contact."""
    if len(args) != 2:
        raise ValueError("Invalid number of arguments. Usage: add-birthday [name] [date]")
    name, date = args
    name = name.capitalize()
    record = book.find(name)
    if record:
        # Birthday class will validate format and raise ValueError if invalid
        record.add_birthday(date)
        return f"Birthday added to contact: {name}."
    return NOT_FOUND_MESSAGE


@input_error
def show_birthday(args, book: AddressBook):
    """Show birthday for a contact."""
    if len(args) != 1:
        raise ValueError("Invalid number of arguments. Usage: show-birthday [name]")
    name = args[0].capitalize()
    record = book.find(name)
    if record:
        if record.birthday:
            # return readable string representation
            return f"{name}`s birthday is {str(record.birthday)}"
        return "Birthday not added to this contact."
    return NOT_FOUND_MESSAGE


@input_error
def birthdays(args, book: AddressBook):
    """Show contacts who have birthdays within the next 7 days."""
    upcoming = book.get_upcoming_birthdays()

    if not upcoming:
        return "No birthdays in the next 7 days."

    # Sort by parsed date using DATE_FORMAT constant
    upcoming.sort(key=lambda x: datetime.strptime(x["congratulation_date"], DATE_FORMAT))

    lines = ["Upcoming birthdays:"]
    for item in upcoming:
        lines.append(f"{item['name']}: {item['congratulation_date']}")

    return "\n".join(lines)