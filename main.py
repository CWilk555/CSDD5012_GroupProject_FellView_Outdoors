
"""Entry point for the FellView Outdoors Equipment Hire.
Shows the main menu and passes the users choices to the classes in the src package."""
from src.customer_records import CustomerRecords, InvalidCustomerError, validate_name, validate_email, validate_address, validate_contact_no
from src.equipment_records import EquipmentRecords,InvalidEquipmentError  


def main():
    """Runs the main menu until the user chooses to exit."""
    records = CustomerRecords()
    equipment_records = EquipmentRecords()

    while True:
        print("\n1. Add customer")
        print("\n2. Add equipment")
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
                

        
        elif choice == "2":
            # Ask for equipment details and validate each input.
            while True:
                try:
                    name = input("Equipment name: ")

                    daily_rate = input("Daily hire rate (£): ")

                    equipment_type = input("Equipment type: ")

                    # Store type-specific attributes.
                    attributes = {}

                    while True:
                        attribute_name = input(
                            "Attribute name (or press Enter to finish): "
                        )

                        if not attribute_name:
                            break

                        attribute_value = input(
                            f"{attribute_name}: "
                        )

                        attributes[attribute_name] = attribute_value

                    new_equipment = equipment_records.add_equipment(
                        name,
                        daily_rate,
                        equipment_type,
                        attributes
                    )

                    print("Added:", new_equipment)
                    break

                except InvalidEquipmentError as e:
                    print("Error:", e)
                    print("Please try again.")
                    
        elif choice == "0":
            break
        else:
            print("Invalid option")

main()
