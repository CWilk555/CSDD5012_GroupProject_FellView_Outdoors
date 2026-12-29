
"""Stores and manages equipment records for Fellview Outdoors."""

class InvalidEquipmentError(Exception):
    """Raised when equipment information is invalid."""
    pass

def validate_equipment_name(name):
    """Checks that an equipment name has been provided."""
    if not name or not name.strip():
        raise InvalidEquipmentError("Equipment name is required.")

    return name.strip()

def validate_daily_rate(rate):
    """Checks that the daily hire rate is a valid positive number."""
    try:
        rate = float(rate)
    except (ValueError, TypeError):
        raise InvalidEquipmentError("Daily rate must be a number.")

    if rate <= 0:
        raise InvalidEquipmentError("Daily rate must be greater than zero.")

    return rate

def validate_equipment_type(equipment_type):
    """Checks that an equipment type has been provided."""
    if not equipment_type or not equipment_type.strip():
        raise InvalidEquipmentError("Equipment type is required.")

    return equipment_type.strip()

class Equipment:
    """Represents an individual piece of equipment."""

    def __init__(self, equipment_id, name, daily_rate,
                 equipment_type, attributes):
        self.equipment_id = equipment_id
        self.name = name
        self.daily_rate = daily_rate
        self.equipment_type = equipment_type
        self.attributes = attributes
        self.available = True

    def __str__(self):
        return (
            f"ID: {self.equipment_id}, "
            f"Name: {self.name}, "
            f"Daily Rate: £{self.daily_rate:.2f}, "
            f"Type: {self.equipment_type}, "
            f"Attributes: {self.attributes}, "
            f"Available: {self.available}"
        )

    def update(self, booking):
        """Called by a booking when it changes, frees this equipment if booking was cancelled"""
        if booking.status == "Cancelled":
            self.available = True

            
class EquipmentRecords:
    """Manages the equipment catalogue."""

    def __init__(self):
        self.equipment = {}
        self.next_id = 1

    def add_equipment(self, name, daily_rate,
                      equipment_type, attributes=None):
        """Validates and adds a new piece of equipment."""

        name = validate_equipment_name(name)
        daily_rate = validate_daily_rate(daily_rate)
        equipment_type = validate_equipment_type(equipment_type)

        if attributes is None:
            attributes = {}

        if not isinstance(attributes, dict):
            raise InvalidEquipmentError(
                "Equipment attributes must be provided as a dictionary."
            )

        # Generate a unique equipment identifier.
        equipment_id = f"EQ{self.next_id:03d}"

        new_equipment = Equipment(
            equipment_id,
            name,
            daily_rate,
            equipment_type,
            attributes
        )

        self.equipment[equipment_id] = new_equipment
        self.next_id += 1

        return new_equipment

    def get_equipment(self, equipment_id):
        """Retrieves equipment using its unique identifier."""

        if equipment_id not in self.equipment:
            raise InvalidEquipmentError(
                "Equipment not found."
            )

        return self.equipment[equipment_id]
