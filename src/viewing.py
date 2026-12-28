from src.customer_records import CustomerRecords
from src.equipment_records import EquipmentRecords,InvalidEquipmentError  
from src.booking_records import BookingRecords, InvalidBookingError, validate_booking_date

def customer_id_search(search_query, records):
    for customer in records.customers:
        if search_query == str(customer.customer_id):
            print(f"ID match: {customer}")
            break
    else:
        print("Customer not found") 

def customer_name_search(search_query, records):
    found = False
    for customer in records.customers:
        if search_query and search_query in customer.fullname().lower(): #This line allows for partial name search but disallows simple white space
            print(f"Name match: {customer}")
            found = True
    if not found:
        print("Customer not found")
        
def equipment_id_search(search_query, equipment_records):
    try:
        equipment = equipment_records.get_equipment(search_query)
        print(f"ID match {equipment}")
        
    except InvalidEquipmentError as error:
        print(error)

def equipment_name_search(search_query, equipment_records):
    found = False
    for equipment in equipment_records.equipment.values() :
        if search_query and search_query in equipment.name.strip().lower():
            print(f"Name match: {equipment}")
            found = True
    
    if not found:
        print("Equipment not found")
        
def booking_customer_id_search(search_query, booking_records):
    found = False #boolean allows the whole dataset to be searched
    for booking in booking_records.bookings.values():
        
        if search_query == str(booking.customer_id):
            print(f"ID match: {booking}")
            found = True
    if not found:
        print("No Booking found")
        
def booking_customer_name_search(search_query, booking_records, records):
    customer_found = False
    booking_found = False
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

def booking_equipment_id_search(search_query, booking_records):
    found = False #boolean allows the whole dataset to be searched
    for booking in booking_records.bookings.values():
        
        if search_query == str(booking.equipment_id):
            print(f"ID match: {booking}")
            found = True
    if not found:
        print("No Booking found")

def booking_equipment_name_search(search_query, booking_records, equipment_records):
    equipment_found = False
    booking_found = False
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
        
def booking_id_search(search_query, booking_records):
    found = False #boolean allows the whole dataset to be searched
    for booking in booking_records.bookings.values():
        
        if search_query == str(booking.booking_id):
            print(f"ID match: {booking}")
            found = True
    if not found:
        print("No Booking found")

def booking_dates_search(start_date, end_date, booking_records):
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
            
