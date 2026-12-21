        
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
        print("\n3. View Records")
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
                    
        elif choice == "3":
            #Option allows for viewing of equipment information - amount in stock and type
            #and can display customer records, i.e names and number of customers.
            choosing = True
            while choosing == True:
                
                print("What type of information would you like to view?")
                print("1 for customer records")
                print("2 for equipment records")
                leave_menu = input("Press Q to exit to main menu: ")
                if leave_menu.lower() != "q":
                    
                    record_choice = input("Select a record type: ")
                    if record_choice == "1":
                        print("Customer Records")
                        print("1 for a list of ID's and the number of records")
                        print("2 to search for an individual record by ID")
                        print("3 to search for a record by name")
    
                        search_option = input("What would you like to search for: ")
                        if search_option == "1":
                            print("Total customers: ", len(records.customers))
                            for customer in records.customers:
                                print(customer.customer_id)
    
                        elif search_option == "2":
                            search_query = input("Enter the customer ID: ")
                            for customer in records.customers:
                                if search_query == str(customer.customer_id):
                                    print(f"ID match: {customer}")
                                    break
                            else:
                                print("Customer not found") 
    
                        elif search_option == "3":
                            search_query = input("Enter the name of the customer you'd like to search: ").strip().lower()
                            for customer in records.customers:
                                if search_query == customer.fullname().lower():
                                    print(f"Name match: {customer}")
                                    break
                            else:
                                print("Customer not found")
                                
                    if record_choice == "2":
                        print("Equipment Records")
                        print("1 for a list of ID's and the number of records")
                        print("2 to search for an individual record by ID")
                        print("3 to search for a record by name")
    
                        search_option = input("What would you like to search for: ")
                        if search_option == "1":
                            print(f"Total Equipment: {len(equipment_records.equipment)}")
                            for equipment in equipment_records.equipment.values():
                                print(equipment.equipment_id)
                                

                        elif search_option == "2":
                            search_query = input("Enter the Equipment ID: ").strip().upper()
                            try:
                                equipment = equipment_records.get_equipment(search_query)
                                print(f"ID match {equipment}")
                                break
                            except InvalidEquipmentError as error:
                                print(error)

                        elif search_option == "3":
                            search_query = input("Enter the name of the equipment type you'd like to search: ").strip().lower()
                            for equipment in equipment_records.equipment :
                                if search_query == equipment.name.strip().lower():
                                    print(f"Name match: {equipment}")
                                    break
                            else:
                                print("equipment not found")

                elif leave_menu.lower() == "q":
                    choosing = False

        elif choice == "0":
            break
        else:
            print("Invalid option")

main()
