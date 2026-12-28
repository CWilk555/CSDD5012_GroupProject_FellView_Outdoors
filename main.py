        
"""Entry point for the FellView Outdoors Equipment Hire.
Shows the main menu and passes the users choices to the classes in the src package."""
from src.customer_records import CustomerRecords, InvalidCustomerError, validate_name, validate_email, validate_address, validate_contact_no
from src.equipment_records import EquipmentRecords,InvalidEquipmentError  
from src.booking_records import BookingRecords, InvalidBookingError, validate_booking_date


def main():
    """Runs the main menu until the user chooses to exit."""
    records = CustomerRecords()
    equipment_records = EquipmentRecords()
    booking_records = BookingRecords(records, equipment_records)

    while True:
        print("\n1. Add customer")
        print("\n2. Add equipment")
        print("\n3. View Records")
        print("\n4. Create Booking")
        print("\n5. Cancel Booking")
        print("\n6. View Booking")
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
                #loop allows user to leave if so desired
                record_choice = input("Enter desired option or press q to exit to main menu: ")
                if record_choice.lower() != "q":
                    #Lets user pick what information they want to see
                    if record_choice == "1":
                        print("Customer Records")
                        print("1 for a list of ID's and the number of records")
                        print("2 to search for an individual record by ID")
                        print("3 to search for a record by name")
                        
                        #This search allows the user to see the total members and their ID's'
                        search_option = input("What would you like to search for: ")
                        if search_option == "1":
                            print("Total customers: ", len(records.customers))
                            for customer in records.customers:
                                print(f"ID:{customer.customer_id}")
    
                        #THis search allows the user to enter a customers ID and retrieve their info
                        elif search_option == "2":
                            search_query = input("Enter the customer ID: ")
                            for customer in records.customers:
                                if search_query == str(customer.customer_id):
                                    print(f"ID match: {customer}")
                                    break
                            else:
                                print("Customer not found") 
                        
                        #This allows a name search for the same info as above.
                        elif search_option == "3":
                            search_query = input("Enter the name of the customer you'd like to search: ").strip().lower()
                            found = False
                            for customer in records.customers:
                                if search_query and search_query in customer.fullname().lower(): #This line allows for partial name search but disallows simple white space
                                    print(f"Name match: {customer}")
                                    found = True
                            if not found:
                                print("Customer not found")
                            else:
                                print("No more matches")
                                
                    #This section allows for the user to see all equipment info
                    if record_choice == "2":
                        print("Equipment Records")
                        print("1 for a list of ID's and the number of records")
                        print("2 to search for an individual record by ID")
                        print("3 to search for a record by name")
    
                        
                        search_option = input("What would you like to search for: ")
                        #prints total equipnebt and a list of ID's'
                        if search_option == "1":
                            print(f"Total Equipment: {len(equipment_records.equipment)}")
                            for equipment in equipment_records.equipment.values():
                                print(equipment.equipment_id)
                                
                        #Allows for an ID search which returns all Equipment info
                        elif search_option == "2":
                            search_query = input("Enter the Equipment ID: ").strip().upper()
                            try:
                                equipment = equipment_records.get_equipment(search_query)
                                print(f"ID match {equipment}")
                                break
                            except InvalidEquipmentError as error:
                                print(error)
                        #Allows a partial name or full name search that returns all equipment that matches
                        elif search_option == "3":
                            found = False
                            search_query = input("Enter the name of the equipment type you'd like to search: ").strip().lower()
                            for equipment in equipment_records.equipment :
                                if search_query and search_query in equipment.name.strip().lower():
                                    print(f"Name match: {equipment}")
                                    found = True
                            
                            if not found:
                                print("Equipment not found")
                            else:
                                print("No more matches")
                                
                #ends the viewing loop at will
                elif record_choice.lower() == "q":
                    choosing = False


        elif choice == "4":
            try:
                customer_id = int(input("Customer ID: "))
                equipment_id = input("Equipment ID: ").strip().upper()

                start_date = input("Start date (YYYY-MM-DD): ")
                end_date = input("End date (YYYY-MM-DD): ")

                new_booking = booking_records.add_booking(
                    customer_id,
                    equipment_id,
                    start_date,
                    end_date
                )

                print("Booking added:", new_booking)

            except ValueError:
                print("Customer ID must be a number.")

            except InvalidBookingError as error:
                print("Error:", error)
        
        #This option allows all bookings to be viewed. Its separate from the equipment and customer
        #as this section is dedictaed to bookings so the Menus dont get cluttered.
        elif choice == "6":
            #Added a menu similar to other viewing section where user can search by ID, Name, Equipment
            #Also equipment type, ID, Booking dates, etc.
            choosing = True
            while choosing == True:
                print("How would you like to find a booking?")
                print("1 for customer ID")
                print("2 for customer name")
                print("3 for equipment ID")
                print("4 for equipment name")
                print("5 for booking ID")
                print("6 for booking dates")
                print("7 for list of all booking IDs, and the total number of bookings.")
                #loop allows user to leave if so desired
                search_option = input("Enter desired option or press q to exit to main menu: ")
                if search_option.lower() != "q":
                    #Lets user pick what information they want to see
                    if search_option == "7":
                        print("Total Bookings: ", len(booking_records.bookings))
                        for booking in booking_records.bookings.values():
                                print(f"ID:{booking.booking_id}")
                        
                    if search_option == "1":
                        print("Search by customer ID")
                        #THis section allows the user to search for a booking via customer ID
                        search_query = input("Enter the customer ID: ")
                        found = False #boolean allows the whole dataset to be searched
                        for booking in booking_records.bookings.values():
                            
                            if search_query == str(booking.customer_id):
                                print(f"ID match: {booking}")
                                found = True
                        if not found:
                            print("No Booking found")
                        
                    if search_option == "2":
                        print("search by customer name")
                        customer_found = False
                        booking_found = False
                        search_query = input("Enter the name of the customer whose bookings youd like to view: ").strip().lower()
                        #The loop underneath takes the input of the customer name and iterates through the customer records to find the ID
                        #associated with that customer name. It then searches through all of the bookings and prints those with a customer id that matches
                        for customer in records.customers:
                            if search_query and search_query in customer.fullname().lower().strip():
                                customer_found = True
                                
                                for booking in booking_records.bookings.values():
                                    if booking.customer_id == customer.customer_id:
                                        print(booking)
                                        booking_found = True
                        
                        if not customer_found:
                            print("No name match found")
                            
                        elif not booking_found:
                            print("No bookings found")
                        
                    if search_option == "3":
                        print("Search by equipment ID")
                        #THis section allows the user to search for a booking via equipment ID
                        search_query = input("Enter the equipment ID: ")
                        found = False #boolean allows the whole dataset to be searched
                        for booking in booking_records.bookings.values():
                            
                            if search_query == str(booking.equipment_id):
                                print(f"ID match: {booking}")
                                found = True
                        if not found:
                            print("No Booking found")

                    if search_option == "4":
                        print("search by equipment name")
                        equipment_found = False
                        booking_found = False
                        search_query = input("Enter the name of the equipment which bookings you want to see: ").strip().lower()
                        #same as the loop for the customer name search just for the equipment name.
                        for equipment in equipment_records.equipment.values():
                            if search_query and search_query in equipment.name.strip().lower():
                                equipment_found = True
                                
                                for booking in booking_records.bookings.values():
                                    if booking.equipment_id == equipment.equipment_id:
                                        print(booking)
                                        booking_found = True
                        
                        if not equipment_found:
                            print("No name match found")
                            
                        elif not booking_found:
                            print("No bookings found")
                            
                    if search_option == "5":
                        print("search by booking ID")
                        #THis section allows the user to search for a booking via booking ID
                        search_query = input("Enter the booking ID: ")
                        found = False #boolean allows the whole dataset to be searched
                        for booking in booking_records.bookings.values():
                            
                            if search_query == str(booking.booking_id):
                                print(f"ID match: {booking}")
                                found = True
                        if not found:
                            print("No Booking found")
                    
                    if search_option == "6":
                        print("Search by Booking Dates")
                        start_date = input("Enter the starting date, YYYY-MM-DD, or press enter to skip: ").strip()
                        if start_date:
                            start_date = validate_booking_date(start_date, "Start_date")
                        end_date = input("Enter the ending date, YYYY-MM-DD, or press enter to skip: ").strip()
                        if end_date:
                            end_date = validate_booking_date(end_date, "end_date")
                        if end_date and start_date and end_date < start_date:
                            raise InvalidBookingError("End date cannot be before start date")
                        
                        found = False
                        for booking in booking_records.bookings.values():
                            if start_date and end_date:
                                if start_date <= booking.start_date and booking.end_date <= end_date:
                                    print(booking)
                                    found = True
                            
                            elif start_date:
                                if start_date <= booking.start_date:
                                    print(booking)
                                    found = True
                            
                            elif end_date:
                                if end_date >= booking.end_date:
                                    print(booking)
                                    found = True
                        if not found:
                            print("Booking not found")
                                
                elif search_option.lower().strip() == "q":
                    break        
                
                
        elif choice == "0":
            break
        else:
            print("Invalid option")

main()
