from src.customer_records import CustomerRecords

def main():
    records = CustomerRecords()

    while True:
        print("\n1. Add customer")
        print("0.Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            first_name = input("First name:")
            last_name = input("Last name:")
            email = input("Email:")
            address = input("Address:")
            contact_no = input("Contact No:")

            new_customer = records.add_customer(first_name, last_name, email, address, contact_no)
            print("Added:", new_customer)
            
        elif choice == "0":
            break
        else:
            print("Invalid option")

main()