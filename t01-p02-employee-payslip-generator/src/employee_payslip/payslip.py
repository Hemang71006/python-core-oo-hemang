"""Generate employee payslips using salary components."""

from typing import TypedDict


class PayslipDetails(TypedDict):
    """Represent employee payslip details."""

    name: str
    basic_salary: float
    hra: float
    gross_salary: float
    pf: float
    net_pay: float


def calculate_payslip(
    name: str,
    basic_salary: float,
    hra_percentage: float,
    pf_percentage: float,
) -> PayslipDetails:
    """Calculate gross salary, PF deduction, and net salary.

    Args:
        name: Employee name.
        basic_salary: Employee's basic salary.
        hra_percentage: House Rent Allowance percentage.
        pf_percentage: Provident Fund deduction percentage.

    Returns:
        Dictionary containing employee payslip details.

    Raises:
        ValueError: If salary or percentages are negative.
    """
    if not name.strip():
        raise ValueError("Employee name cannot be empty.")

    if basic_salary < 0:
        raise ValueError("Basic salary cannot be negative.")

    if hra_percentage < 0 or pf_percentage < 0:
        raise ValueError("Percentages cannot be negative.")

    # Calculate salary components.
    hra = basic_salary * hra_percentage / 100
    gross_salary = basic_salary + hra

    # PF is calculated on basic salary.
    pf = basic_salary * pf_percentage / 100

    net_pay = gross_salary - pf

    return {
        "name": name,
        "basic_salary": basic_salary,
        "hra": hra,
        "gross_salary": gross_salary,
        "pf": pf,
        "net_pay": net_pay,
    }


def print_payslip(payslip: PayslipDetails) -> None:
    """Display the employee payslip."""
    print("\n========== EMPLOYEE PAYSLIP ==========")
    print(f"Employee       : {payslip['name']}")
    print(f"Basic Salary   : {payslip['basic_salary']:.2f}")
    print(f"HRA            : {payslip['hra']:.2f}")
    print(f"Gross Salary   : {payslip['gross_salary']:.2f}")
    print(f"PF Deduction   : {payslip['pf']:.2f}")
    print("--------------------------------------")
    print(f"Net Pay        : {payslip['net_pay']:.2f}")
    print("======================================")


def main() -> None:
    """Read employee details and generate a payslip."""
    try:
        name = input("Employee name: ")
        basic_salary = float(input("Basic salary: "))
        hra_percentage = float(input("HRA percentage: "))
        pf_percentage = float(input("PF percentage: "))

        payslip = calculate_payslip(
            name,
            basic_salary,
            hra_percentage,
            pf_percentage,
        )

        print_payslip(payslip)

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
