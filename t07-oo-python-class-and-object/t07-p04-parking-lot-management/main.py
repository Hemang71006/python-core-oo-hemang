"""
Problem: Parking Lot Management
Author: Hemang
Date: 2026-12-04
"""

import math


class LotFullError(Exception):
    """Raise when no parking spaces are available."""


class InvalidTicketError(Exception):
    """Raise when a ticket is invalid or has already been used."""


class ParkingLot:
    """Manage occupied spaces and sequential parking tickets."""

    HOURLY_RATE: int = 30

    def __init__(self, capacity: int) -> None:
        if isinstance(capacity, bool) or not isinstance(capacity, int):
            raise TypeError("capacity must be an integer.")
        if capacity <= 0:
            raise ValueError("capacity must be positive.")
        self._capacity = capacity
        self._parked: dict[int, str] = {}
        self._next_ticket_id = 1

    @property
    def available_slots(self) -> int:
        """Return the number of unoccupied spaces."""
        return self._capacity - len(self._parked)

    def park(self, plate: str) -> int:
        """Park a vehicle and return its sequential ticket ID."""
        if not isinstance(plate, str):
            raise TypeError("plate must be a string.")
        cleaned_plate = plate.strip()
        if not cleaned_plate:
            raise ValueError("plate cannot be empty.")
        if self.available_slots == 0:
            raise LotFullError("No free slots")

        ticket_id = self._next_ticket_id
        self._parked[ticket_id] = cleaned_plate
        self._next_ticket_id += 1
        return ticket_id

    def leave(self, ticket_id: int, hours: int | float) -> int | float:
        """Release a valid ticket and return its parking fee."""
        if isinstance(ticket_id, bool) or not isinstance(ticket_id, int):
            raise InvalidTicketError("Ticket ID must be an integer.")
        if ticket_id not in self._parked:
            raise InvalidTicketError("Unknown or already-used ticket ID.")
        if isinstance(hours, bool) or not isinstance(hours, (int, float)):
            raise TypeError("hours must be a number.")
        if not math.isfinite(hours) or hours <= 0:
            raise ValueError("hours must be finite and positive.")

        fee = hours * self.HOURLY_RATE
        # Release the slot only after ticket and duration validation succeeds.
        del self._parked[ticket_id]
        return fee


def main() -> None:
    """Run the parking lot example and handle a full lot clearly."""
    lot = ParkingLot(2)
    print(lot.park("TN01AB1234"))
    print(lot.park("TN02CD5678"))

    try:
        lot.park("TN03EF9999")
    except LotFullError as error:
        print(f"{type(error).__name__}: {error}")

    print(lot.leave(1, hours=3))
    print(lot.available_slots)


if __name__ == "__main__":
    main()
