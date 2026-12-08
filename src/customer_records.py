"""Customer records for the Fellview Outdoors equipment hire.

Contains the InvalidCustomerError exception, validation functions 
for customer details, the Customer class and the CustomerRecords 
class that stores every customer."""


class InvalidCustomerError(Exception):
    """Raised when customer detail fails validation.
    Inherits from Python's built-in exception class."""

    pass

#Validation functions: each one cleans a value, checks it,
#and returns the cleaned value. They are used by both 
#Customer.__init__ and the retry loops in main.py

def validate_name(value, field):
    """Clean and validate a first or last name."""
    value = value.strip().title()
    if value == "":
        raise InvalidCustomerError(f"{field} cannot be empty")
    return value

def validate_address(value):
    value = value.strip().title()
    if value == "":
        raise InvalidCustomerError("Address cannot be empty")
    return value

def validate_email(value):
    value = value.strip().lower()
    if "@" not in value:
        raise InvalidCustomerError("Email must be a valid email address")
    return value

def validate_contact_no(value):
    if not value.isdigit():
        raise InvalidCustomerError("Contact number must contain only digits")
    
    if len(value) != 11:
        raise InvalidCustomerError(f"{value} must contain 11 digits")
    return value

class Customer:
    """Represents a single customer of FellView Outdoors
    Each customer is given a unique ID automatically when created."""
    #Class variable shared by all customers, holds the next ID to give out
    next_id = 1

    def __init__(self, first_name, last_name, email, address, contact_no):
        self.first_name = validate_name(first_name, "First name")
        self.last_name = validate_name(last_name, "Last name")
        self.email = validate_email(email)
        self.address =  validate_address(address)
        self.contact_no = validate_contact_no(contact_no)

        
        # The system automatically applies an incremental id as customers are created,
        #ID is assigned last, so rejected customers do not use up numbers.
        self.customer_id = Customer.next_id   
        Customer.next_id += 1                 

    def fullname(self):   # Returns full name of customer combining first and last name
        return '{} {}'.format(self.first_name, self.last_name)

    def __str__(self):
        return f"ID {self.customer_id}: {self.first_name} {self.last_name} - {self.email} - {self.address} - {self.contact_no}"


class CustomerRecords:

    def __init__(self):
        self.customers = []

    def add_customer(self, first_name, last_name, email, address, contact_no):
        """Creates a new customer and adds them to the records.
        Returns the new customer object.
        Raises InvalidCustomerError: If any detail is invalid."""
        new_customer = Customer(first_name, last_name, email, address, contact_no)
        self.customers.append(new_customer)
        return new_customer






