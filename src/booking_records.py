"""Stores and manages booking records for Fellview Outdoors."""

from datetime import date


class InvalidBookingError(Exception):
    """Raised when booking information is invalid."""
    pass


# Validation functions: each one checks the booking information
# before it is stored in the booking records.

def validate_booking_date(value, field):
    """Checks that a booking date is valid."""

    try:
        # Convert the entered date into a date object.
        if isinstance(value, date):
            booking_date = value
        else:
            booking_date = date.fromisoformat(value.strip())

    except (ValueError, TypeError, AttributeError):
        raise InvalidBookingError(
            f"{field} must be a valid date (YYYY-MM-DD)."
        )

    return booking_date


class Booking:
    """Represents an individual equipment hire booking."""

    def __init__(self, booking_id, customer_id, equipment_id,
                 start_date, end_date):

        self.booking_id = booking_id
        self.customer_id = customer_id
        self.equipment_id = equipment_id
        self.start_date = start_date
        self.end_date = end_date
        self.status = "Confirmed"
        self.observers = []            

    def __str__(self):
        """Returns the booking details as a readable string."""

        return (
            f"Booking ID: {self.booking_id}, "
            f"Customer ID: {self.customer_id}, "
            f"Equipment ID: {self.equipment_id}, "
            f"Start Date: {self.start_date}, "
            f"End Date: {self.end_date}, "
            f"Status: {self.status}"
        )

    def attach(self,observer):
        """Adds observers that want to be updated about change"""
        self.observers.append(observer)

    def notify(self):
        """Tells observers that cancellation happened"""
        for observer in self.observers:
            observer.update(self)

    def cancel(self):
        """Cancellation, state changes, an notifies all observers"""
        self.status = "Cancelled"
        self.notify()
    


class BookingRecords:
    """Manages all equipment hire bookings."""

    def __init__(self, customer_records, equipment_records):
        self.bookings = {}
        self.next_id = 1

        # References to the existing customer and equipment records.
        self.customer_records = customer_records
        self.equipment_records = equipment_records

    def add_booking(self, customer_id, equipment_id,
                    start_date, end_date):
        """Validates and adds a new equipment hire booking."""

        # Check that the customer exists.
        customer_found = False

        for customer in self.customer_records.customers:
            if customer.customer_id == customer_id:
                customer_found = True
                break

        if not customer_found:
            raise InvalidBookingError("Customer not found.")

        # Check that the equipment exists.
        if equipment_id not in self.equipment_records.equipment:
            raise InvalidBookingError("Equipment not found.")

        # Validate the booking dates.
        start_date = validate_booking_date(
            start_date, "Start date"
        )

        end_date = validate_booking_date(
            end_date, "End date"
        )

        # Ensure the end date is not before the start date.
        if end_date < start_date:
            raise InvalidBookingError(
                "End date cannot be before the start date."
            )

        # Generate a unique booking identifier.
        booking_id = f"BK{self.next_id:03d}"

        new_booking = Booking(
            booking_id,
            customer_id,
            equipment_id,
            start_date,
            end_date
        )

        # Observer pattern: the equipment is notified when this booking changes
        equipment = self.equipment_records.get_equipment(equipment_id)
        new_booking.attach(equipment)

        # Store the new booking in the records dictionary.
        self.bookings[booking_id] = new_booking
        self.next_id += 1

        return new_booking

    def get_booking(self, booking_id):
        """Retrieves a booking using its unique identifier."""

        if booking_id not in self.bookings:
            raise InvalidBookingError("Booking not found.")

        return self.bookings[booking_id]

    def cancel_booking(self, booking_id):
        """Cancels a booking by ID. Raises InvalidBookingError if not found or already cancelled"""
        booking_id = booking_id.upper().strip()
        booking = self.get_booking(booking_id)

        if booking.status == "Cancelled":
            raise InvalidBookingError("Booking is already cancelled")
        
        booking.cancel()

        return booking

