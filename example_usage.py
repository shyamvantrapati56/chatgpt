"""Example usage of the apart-hotel management system."""
from datetime import date, datetime, timedelta

from hotel_management import (
    ApartHotelSystem,
    Booking,
    Employee,
    EmployeeRole,
    Guest,
    RestaurantReservation,
    RestaurantTable,
    Room,
    RoomType,
)


def build_demo_system() -> ApartHotelSystem:
    system = ApartHotelSystem()

    # Rooms
    system.add_room(Room(number="S-101", room_type=RoomType.STUDIO, rate=80.0))
    system.add_room(Room(number="A-201", room_type=RoomType.ONE_BHK, rate=120.0))
    system.add_room(Room(number="B-301", room_type=RoomType.TWO_BHK, rate=180.0))
    system.add_room(Room(number="C-401", room_type=RoomType.THREE_BHK, rate=240.0))

    # Staff
    system.add_employee(
        Employee(id="E-01", name="Anita", role=EmployeeRole.RECEPTION, contact="+1-555-0101")
    )
    system.add_employee(
        Employee(id="E-02", name="Luis", role=EmployeeRole.HOUSEKEEPING, contact="+1-555-0102")
    )
    system.add_employee(
        Employee(id="E-03", name="Mei", role=EmployeeRole.RESTAURANT, contact="+1-555-0103")
    )

    # Restaurant tables
    system.add_table(RestaurantTable(id="T1", seats=2))
    system.add_table(RestaurantTable(id="T2", seats=4))
    system.add_table(RestaurantTable(id="T3", seats=6))

    return system


def demo() -> None:
    system = build_demo_system()

    # Register guest and booking
    guest = Guest(id="G-01", name="Alex Guest", contact="guest@example.com")
    system.add_guest(guest)

    booking = Booking(
        id="BKG-1001",
        room_number="A-201",
        guest_id=guest.id,
        check_in_date=date.today(),
        check_out_date=date.today() + timedelta(days=3),
    )
    system.create_booking(booking)

    # Staff attendance
    system.check_in("E-02", datetime.now())
    system.check_out("E-02", datetime.now() + timedelta(hours=8))

    # Restaurant reservation
    reservation = RestaurantReservation(
        id="RSV-5001",
        table_id="T2",
        guest_id=guest.id,
        reservation_time=datetime.now() + timedelta(hours=2),
        party_size=3,
        notes="Window seat",
    )
    system.reserve_table(reservation)

    # Checkout flow
    system.checkout(booking.id)
    system.clear_reservation(reservation.id)

    print("Rooms:", system.list_rooms())
    print("Employees:", system.list_employees())
    print("Bookings:", system.list_bookings())
    print("Attendance records:", system.attendance)
    print("Reservations:", system.restaurant_reservations)


if __name__ == "__main__":
    demo()
