# Apart-hotel management sample

This repository contains a lightweight, in-memory Python module that can help manage an apart-hotel. It includes support for rooms (Studio, 1BHK, 2BHK, 3BHK), employees (reception, housekeeping, restaurant, security, management), guests, bookings, attendance, and restaurant tables/reservations.

## Quick start

1. (Optional) Create a virtual environment and activate it.
2. Run the demo to see the system in action:

```bash
python example_usage.py
```

The script will:
- Create sample rooms and employees.
- Register a guest and booking.
- Record staff attendance.
- Make and clear a restaurant reservation.
- Print the resulting in-memory state.

## Using the system in your own code

Import and use `ApartHotelSystem` along with the domain models:

```python
from hotel_management import ApartHotelSystem, Room, RoomType, Employee, EmployeeRole

system = ApartHotelSystem()
system.add_room(Room(number="A-101", room_type=RoomType.STUDIO, rate=90.0))
system.add_employee(Employee(id="E-10", name="Sam", role=EmployeeRole.RECEPTION))
```

The code is intentionally framework-free so it can be adapted for CLIs, web APIs, or background tasks.
