

class Customer:
    next_id = 1

    def __init__(self, first_name, last_name, email, address, contact_no):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.address = address
        self.contact_no = contact_no
        
        # The system automatically applies an incremental id as customers are created#
        self.customer_id = Customer.next_id   
        Customer.next_id += 1                 

    def fullname(self):   # Returns full name of customer combining first and last name#
        return '{} {}'.format(self.first_name, self.last_name)

    def __str__(self):
        return f"ID {self.customer_id}: {self.first_name}  {self.last_name} - {self.email} -{self.address} - {self.contact_no}"


class CustomerRecords:

    def __init__(self):
        self.customers = []

    def add_customer(self, first_name, last_name, email, address, contact_no):
        new_customer = Customer(first_name, last_name, email, address, contact_no)
        self.customers.append(new_customer)
        return new_customer






