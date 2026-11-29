"""Calculate electricity bills using tariff slabs."""

from typing import TypedDict


# Tariff configuration
FIXED_CHARGE = 50.00
FIRST_SLAB_LIMIT = 100
SECOND_SLAB_LIMIT = 200
SECOND_SLAB_RATE = 2.50
THIRD_SLAB_RATE = 4.00


class BillDetails(TypedDict):
    """Represent the calculated electricity bill."""

    units: int
    energy_charge: float
    fixed_charge: float
    total_payable: float


def calculate_bill(units: int) -> BillDetails:
    """Calculate the electricity bill for the given units consumed.

    Args:
        units: Electricity units consumed during the month.

    Returns:
        Dictionary containing units, energy charge, fixed charge,
        and total payable amount.

    Raises:
        ValueError: If the consumed units are negative.
    """
    if units < 0:
        raise ValueError("Units consumed cannot be negative.")

    if units <= FIRST_SLAB_LIMIT:
        energy_charge = 0.00

    elif units <= SECOND_SLAB_LIMIT:
        energy_charge = (units - FIRST_SLAB_LIMIT) * SECOND_SLAB_RATE

    else:
        second_slab_units = SECOND_SLAB_LIMIT - FIRST_SLAB_LIMIT
        third_slab_units = units - SECOND_SLAB_LIMIT

        energy_charge = (
            second_slab_units * SECOND_SLAB_RATE + third_slab_units * THIRD_SLAB_RATE
        )

    total_payable = energy_charge + FIXED_CHARGE

    return {
        "units": units,
        "energy_charge": energy_charge,
        "fixed_charge": FIXED_CHARGE,
        "total_payable": total_payable,
    }


def print_bill(bill: BillDetails) -> None:
    """Display the calculated electricity bill."""
    print(f"Units: {bill['units']}")
    print(f"Energy charge: {bill['energy_charge']:.2f}")
    print(f"Fixed charge: {bill['fixed_charge']:.2f}")
    print(f"Total payable: {bill['total_payable']:.2f}")


def main() -> None:
    """Read electricity consumption and display the bill."""
    try:
        units = int(input("Units consumed: "))
        bill = calculate_bill(units)
        print_bill(bill)

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
