"""Calculate courier shipping costs using Literal and Decimal."""

from decimal import Decimal
from typing import Literal

Service = Literal["standard", "express"]
Zone = Literal["local", "national"]

TWO_DECIMAL_PLACES = Decimal("0.01")
INSURANCE_RATE = Decimal("0.02")

# Decimal constants keep every money calculation exact, including multipliers.
SERVICE_RATES: dict[Service, tuple[Decimal, Decimal]] = {
    "standard": (Decimal("40"), Decimal("12")),
    "express": (Decimal("90"), Decimal("20")),
}
ZONE_MULTIPLIERS: dict[Zone, Decimal] = {
    "local": Decimal("1"),
    "national": Decimal("1.5"),
}


def ship_cost(
    service: Service,
    weight_kg: float,
    zone: Zone,
    insured: bool = False,
) -> Decimal:
    """Calculate the shipping cost for one parcel.

    Args:
        service: Either ``"standard"`` or ``"express"``.
        weight_kg: Parcel weight in kilograms.
        zone: Either ``"local"`` or ``"national"``.
        insured: Whether to add the 2 percent insurance charge.

    Returns:
        The final cost as a ``Decimal`` with exactly two decimal places.

    Raises:
        ValueError: If the weight is negative/non-finite, or if a caller
            bypasses the ``Literal`` hints and supplies an unknown service
            or zone at runtime.
    """
    # Convert from the string form so 2.5 becomes Decimal("2.5"), not an
    # approximation of the binary float stored by Python.
    weight = Decimal(str(weight_kg))

    if not weight.is_finite():
        raise ValueError("Weight must be a finite number.")

    if weight < 0:
        raise ValueError("Weight cannot be negative.")

    try:
        base_charge, per_kg_charge = SERVICE_RATES[service]
    except KeyError as error:
        raise ValueError(f"Unsupported service: {service}") from error

    try:
        zone_multiplier = ZONE_MULTIPLIERS[zone]
    except KeyError as error:
        raise ValueError(f"Unsupported zone: {zone}") from error

    # Base charge + weight charge, then the zone multiplier.
    cost = (base_charge + per_kg_charge * weight) * zone_multiplier

    # Insurance is applied to the already-multiplied zone cost.
    if insured:
        cost += cost * INSURANCE_RATE

    return cost.quantize(TWO_DECIMAL_PLACES)


def main() -> None:
    """Calculate and display the workbook sample shipment."""
    cost = ship_cost("express", 2.5, "national", insured=True)
    print(cost)


if __name__ == "__main__":
    main()
