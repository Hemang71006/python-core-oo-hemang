"""
Problem: Patient Record with Safe Defaults
Author: Hemang
Date: 04-12-2026

Model patient records whose allergies list defaults safely per instance.
"""

from dataclasses import dataclass, field


@dataclass
class Patient:
    """Represent a patient record with a safe default allergies list."""

    name: str
    age: int
    allergies: list[str] = field(default_factory=list)


def main() -> None:
    """Run the patient record example."""
    p1 = Patient("Asha", 34)
    p1.allergies.append("penicillin")

    p2 = Patient("Ravi", 41)

    print(p1)
    print(p2.allergies)


if __name__ == "__main__":
    main()
