"""In-memory apart-hotel management system."""
from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime
from typing import Dict, List, Optional

from .models import (
    AttendanceRecord,
    Booking,
    Employee,
    EmployeeRole,
    Guest,
    RestaurantReservation,
    RestaurantTable,
    Room,
    RoomType,
)


class ApartHotelSystem:
    """Manage rooms, staff, restaurant, and attendance for an apart-hotel."""

    def __init__(self) -> None:
        self.rooms: Dict[str, Room] = {}
        self.employees: Dict[str, Employee] = {}
        self.guests: Dict[str, Guest] = {}
        self.bookings: Dict[str, Booking] = {}
        self.attendance: List[AttendanceRecord] = []
        self.restaurant_tables: Dict[str, RestaurantTable] = {}
        self.restaurant_reservations: Dict[str, RestaurantReservation] = {}
        self.room_history: Dict[str, List[str]] = defaultdict(list)

    # Room management
    def add_room(self, room: Room) -> None:
        if room.number in self.rooms:
            raise ValueError(f"Room {room.number} already exists")
        self.rooms[room.number] = room

    def update_room_availability(self, room_number: str, available: bool) -> None:
        room = self._require_room(room_number)
        room.is_available = available

    def list_rooms(self, room_type: Optional[RoomType] = None) -> List[Room]:
        rooms = list(self.rooms.values())
        if room_type:
            rooms = [room for room in rooms if room.room_type == room_type]
        return rooms

    # Guest management
    def add_guest(self, guest: Guest) -> None:
        if guest.id in self.guests:
            raise ValueError(f"Guest {guest.id} already exists")
        self.guests[guest.id] = guest

    # Booking management
    def create_booking(
        self,
        booking: Booking,
    ) -> None:
        if booking.id in self.bookings:
            raise ValueError(f"Booking {booking.id} already exists")
        room = self._require_room(booking.room_number)
        if not room.is_available:
            raise ValueError(f"Room {room.number} is not available")
        room.is_available = False
        self.bookings[booking.id] = booking
        self.room_history[booking.room_number].append(booking.id)

    def checkout(self, booking_id: str) -> None:
        booking = self._require_booking(booking_id)
        room = self._require_room(booking.room_number)
        room.is_available = True
        booking.paid = True

    def list_bookings(self, active_only: bool = False) -> List[Booking]:
        bookings = list(self.bookings.values())
        if active_only:
            today = date.today()
            bookings = [
                b
                for b in bookings
                if b.check_in_date <= today <= b.check_out_date and not b.paid
            ]
        return bookings

    # Employee management
    def add_employee(self, employee: Employee) -> None:
        if employee.id in self.employees:
            raise ValueError(f"Employee {employee.id} already exists")
        self.employees[employee.id] = employee

    def list_employees(self, role: Optional[EmployeeRole] = None) -> List[Employee]:
        employees = list(self.employees.values())
        if role:
            employees = [e for e in employees if e.role == role]
        return employees

    # Attendance
    def check_in(self, employee_id: str, time: Optional[datetime] = None) -> AttendanceRecord:
        employee = self._require_employee(employee_id)
        record = AttendanceRecord(employee_id=employee.id, check_in=time or datetime.now())
        self.attendance.append(record)
        return record

    def check_out(self, employee_id: str, time: Optional[datetime] = None) -> AttendanceRecord:
        # Find the latest unmatched check-in
        for record in reversed(self.attendance):
            if record.employee_id == employee_id and record.check_out is None:
                record.check_out = time or datetime.now()
                return record
        raise ValueError(f"Employee {employee_id} does not have an open attendance record")

    # Restaurant
    def add_table(self, table: RestaurantTable) -> None:
        if table.id in self.restaurant_tables:
            raise ValueError(f"Table {table.id} already exists")
        self.restaurant_tables[table.id] = table

    def reserve_table(self, reservation: RestaurantReservation) -> None:
        if reservation.id in self.restaurant_reservations:
            raise ValueError(f"Reservation {reservation.id} already exists")
        table = self._require_table(reservation.table_id)
        if not table.is_available:
            raise ValueError(f"Table {table.id} is not available")
        if reservation.party_size > table.seats:
            raise ValueError("Party size exceeds table capacity")
        table.is_available = False
        self.restaurant_reservations[reservation.id] = reservation

    def clear_reservation(self, reservation_id: str) -> None:
        reservation = self._require_reservation(reservation_id)
        table = self._require_table(reservation.table_id)
        table.is_available = True
        del self.restaurant_reservations[reservation_id]

    # Helper lookups
    def _require_room(self, room_number: str) -> Room:
        try:
            return self.rooms[room_number]
        except KeyError as exc:
            raise ValueError(f"Room {room_number} not found") from exc

    def _require_employee(self, employee_id: str) -> Employee:
        try:
            return self.employees[employee_id]
        except KeyError as exc:
            raise ValueError(f"Employee {employee_id} not found") from exc

    def _require_booking(self, booking_id: str) -> Booking:
        try:
            return self.bookings[booking_id]
        except KeyError as exc:
            raise ValueError(f"Booking {booking_id} not found") from exc

    def _require_table(self, table_id: str) -> RestaurantTable:
        try:
            return self.restaurant_tables[table_id]
        except KeyError as exc:
            raise ValueError(f"Table {table_id} not found") from exc

    def _require_reservation(self, reservation_id: str) -> RestaurantReservation:
        try:
            return self.restaurant_reservations[reservation_id]
        except KeyError as exc:
            raise ValueError(f"Reservation {reservation_id} not found") from exc
