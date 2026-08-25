# Movie Ticket Booking Calculator

A beginner Python project that calculates the final price of a movie
ticket based on the customer's age, seat type, show time, membership
status, and whether the booking is made on a weekend.

## Features

- Age eligibility verification
- Evening show eligibility
- Membership discount calculation
- Weekend and Evening additional charges
- Seat-type service charges
- Final ticket price calculation
- Basic input validation
- Interactive command-line interface

## Technologies

- Python 3
- Functions
- Conditional statements
- Boolean logic
- User input
- Exception handling

## Pricing Rules

| Condition | Price |
|---|---:|
| Base ticket | $15 |
| Premium seat | +$5 |
| Gold seat | +$3 |
| Standard seat | +$1 |
| Evening / Weekend | +$2 |
| Eligible member aged 21+ | -$3 |

## Example

```text
=== Movie Ticket Booking Calculator ===

Enter your age: 21
Enter seat type (Standard, Gold, Premium): Gold
Enter show time (Morning, Afternoon, Evening): Evening
Are you a member? (yes/no): no
Is the show on a weekend? (yes/no): no

Final price of ticket: 20
