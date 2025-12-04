"""Domain models for the apart-hotel system."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from enum import Enum
from typing import Optional


class RoomType(str, Enum):
    STUDIO = "studio"
    ONE_BHK = "1bhk"
    TWO_BHK = "2bhk"
    THREE_BHK = "3bhk"


@dataclass
class Room:
    number: str
    room_type: RoomType
    rate: float
    is_available: bool = True


class EmployeeRole(str, Enum):
    RECEPTION = "reception"
    HOUSEKEEPING = "housekeeping"
    RESTAURANT = "restaurant"
    SECURITY = "security"
    MANAGEMENT = "management"


@dataclass
class Employee:
    id: str
    name: str
    role: EmployeeRole
    contact: Optional[str] = None


@dataclass
class AttendanceRecord:
    employee_id: str
    check_in: datetime
    check_out: Optional[datetime] = None


@dataclass
class Guest:
    id: str
    name: str
    contact: Optional[str] = None


@dataclass
class Booking:
    id: str
    room_number: str
    guest_id: str
    check_in_date: date
    check_out_date: date
    paid: bool = False


@dataclass
class RestaurantTable:
    id: str
    seats: int
    is_available: bool = True


@dataclass
class RestaurantReservation:
    id: str
    table_id: str
    guest_id: str
    reservation_time: datetime
    party_size: int
    notes: str = ""
