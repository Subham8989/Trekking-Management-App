from enum import Enum

class BookingStatus(Enum):
  BOOKED = "booked"
  COMPLETED = "completed"
  CANCELLED = "cancelled"