
"""Entry point for the FellView Outdoors Equipment Hire.
Shows the main menu and passes the users choices to the classes in the src package."""
from src.customer_records import CustomerRecords, InvalidCustomerError, validate_name, validate_email, validate_address, validate_contact_no
    


def main():
    """Runs the main menu until the user chooses to exit."""
    records = CustomerRecords()

    while True:
        print("\n1. Add customer")
        print("0. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            #Ask for each detail in turn and keep asking until it is valid.
            while True:
                try:
                    first_name = validate_name(input("First name: "), "First name")
                    break
                except InvalidCustomerError as e:
                    print("Error:", e)
            while True:
                try:
                    last_name = validate_name(input("Last name: "), "Last name")
                    break
                except InvalidCustomerError as e:
                    print("Error:", e)
            while True:
                try:
                    email = validate_email(input("Email: "))
                    break
                except InvalidCustomerError as e:
                    print("Error:", e)
            while True:
                try:
                    address = validate_address(input("Address: "))
                    break
                except InvalidCustomerError as e:
                    print("Error:", e)
            while True:
                try:
                    contact_no = validate_contact_no(input("Contact No: "))
                    break
                except InvalidCustomerError as e:
                    print("Error:", e)
            #Created once outside the loop so customers are kept between menu choices.
            #Every value has been validated.
            new_customer = records.add_customer(first_name, last_name, email, address, contact_no)
            print("Added:", new_customer)
                

        elif choice == "0":
            break
        else:
            print("Invalid option")

main()