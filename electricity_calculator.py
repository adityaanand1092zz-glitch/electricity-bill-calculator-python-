# Electricity Bill Calculator
# Course: Computational Thinking and Programming (2026CSAE100)
# Group Members:
#   - Aditya Anand (S26CSEU3028)
#   - Gunjan Raj (S26CSEU3131)
#   - Mayank Raj (S26CSEU3021)
#   - Bhavya Bhaskar (S26CSEU2801)


def calculate_slab_charges(units):
    """Calculate energy charges based on progressive tariff slabs."""
    slab_breakdown = []
    remaining_units = units
    total_energy_charge = 0.0

    # Define slabs: (slab_limit, rate_per_unit, label)
    slabs = [
        (100, 3.50, "First 100 units (0 - 100)"),
        (100, 5.00, "Next 100 units (101 - 200)"),
        (200, 6.50, "Next 200 units (201 - 400)"),
        (float("inf"), 8.00, "Above 400 units (> 400)"),
    ]

    for limit, rate, label in slabs:
        if remaining_units <= 0:
            break
        slab_units = min(remaining_units, limit)
        charge = slab_units * rate
        total_energy_charge += charge
        slab_breakdown.append((label, slab_units, rate, charge))
        remaining_units -= slab_units

    return total_energy_charge, slab_breakdown


def generate_bill(customer_name, meter_number, units_consumed):
    """Compute full bill details and print an itemized receipt."""
    fixed_meter_charge = 100.00
    tax_rate = 0.05  # 5% electricity duty / tax

    energy_charge, slab_breakdown = calculate_slab_charges(units_consumed)
    subtotal = energy_charge + fixed_meter_charge
    tax_amount = subtotal * tax_rate
    total_payable = subtotal + tax_amount

    print("
" + "=" * 54)
    print("           ELECTRICITY BILL RECEIPT")
    print("=" * 54)
    print(f"Customer Name   : {customer_name}")
    print(f"Meter Number    : {meter_number}")
    print(f"Units Consumed  : {units_consumed:.2f} kWh")
    print("-" * 54)
    print(f"{'Tariff Slab':<28} {'Units':>7} {'Rate':>7} {'Amount':>9}")
    print("-" * 54)

    for label, s_units, rate, charge in slab_breakdown:
        print(f"{label:<28} {s_units:>7.1f} {rate:>7.2f} {charge:>9.2f}")

    print("-" * 54)
    print(f"{'Total Energy Charges':<42} Rs. {energy_charge:>7.2f}")
    print(f"{'Fixed Meter Charge':<42} Rs. {fixed_meter_charge:>7.2f}")
    print(f"{'Subtotal':<42} Rs. {subtotal:>7.2f}")
    print(f"{'Electricity Duty / Tax (5%)':<42} Rs. {tax_amount:>7.2f}")
    print("=" * 54)
    print(f"{'TOTAL PAYABLE AMOUNT':<42} Rs. {total_payable:>7.2f}")
    print("=" * 54 + "
")


def main():
    print("=== Residential Electricity Bill Calculator ===")
    customer_name = input("Enter Customer Name: ").strip()
    if not customer_name:
        customer_name = "Valued Customer"

    meter_number = input("Enter Meter Number: ").strip()
    if not meter_number:
        meter_number = "MTR-0000"

    while True:
        try:
            units = float(input("Enter Total Units Consumed (kWh): "))
            if units < 0:
                print("Error: Units consumed cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Error: Invalid input. Please enter a valid numeric value.")

    generate_bill(customer_name, meter_number, units)


if __name__ == "__main__":
    main()
