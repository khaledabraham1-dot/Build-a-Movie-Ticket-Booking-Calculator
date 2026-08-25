def calculate_ticket_price(
    base_price,
    age,
    seat_type,
    show_time,
    is_member,
    is_weekend
):
    """Calculate the final movie ticket price."""

    # Check age eligibility
    if age <= 17:
        print("User is not eligible to book a ticket.")
        return None

    print("User is eligible to book a ticket.")

    # Check Evening show eligibility
    if age >= 21:
        print("User is eligible for Evening shows.")
    else:
        print("User is not eligible for Evening shows.")

    # Calculate membership discount
    discount = 0

    if is_member and age >= 21:
        discount = 3
        print("User qualifies for membership discount.")
    else:
        print("User does not qualify for membership discount.")

    print("Discount:", discount)

    # Calculate extra charges
    extra_charges = 0

    if is_weekend or show_time == "Evening":
        extra_charges = 2
        print("Extra charges will be applied.")
    else:
        print("No extra charges will be applied.")

    print("Extra charges:", extra_charges)

    # Check final booking condition
    if age >= 21 or (
        age >= 18 and (show_time != "Evening" or is_member)
    ):
        print("Ticket booking condition satisfied.")

        # Calculate service charges based on seat type
        if seat_type == "Premium":
            service_charges = 5
        elif seat_type == "Gold":
            service_charges = 3
        else:
            service_charges = 1

        print("Service charges:", service_charges)

        # Calculate final price
        final_price = (
            base_price
            + extra_charges
            + service_charges
            - discount
        )

        print("Final price of ticket:", final_price)

        return final_price

    print("Ticket booking failed due to restrictions.")
    return None


def main():
    """Get user information and calculate the ticket price."""

    print("=== Movie Ticket Booking Calculator ===")

    try:
        age = int(input("Enter your age: "))

        seat_type = input(
            "Enter seat type (Standard, Gold, Premium): "
        ).strip().title()

        show_time = input(
            "Enter show time (Morning, Afternoon, Evening): "
        ).strip().title()

        membership = input(
            "Are you a member? (yes/no): "
        ).strip().lower()

        weekend = input(
            "Is the show on a weekend? (yes/no): "
        ).strip().lower()

        is_member = membership == "yes"
        is_weekend = weekend == "yes"

        base_price = 15

        print("\n--- Booking Summary ---")

        calculate_ticket_price(
            base_price=base_price,
            age=age,
            seat_type=seat_type,
            show_time=show_time,
            is_member=is_member,
            is_weekend=is_weekend
        )

    except ValueError:
        print("Please enter a valid age.")


if __name__ == "__main__":
    main()
