SEPARATOR_WIDE = "=" * 60
SEPARATOR_THIN = "-" * 60

def print_numbered_menu(items, title=""):
    if title:
        print(f"\n  {title}")
    for i, item in enumerate(items, 1):
        print(f"    {i}. {item}")

def print_header(title):
    print("\n" + SEPARATOR_WIDE)
    print(f"  {title}")
    print(SEPARATOR_WIDE)


def print_section(title):
    print("\n" + SEPARATOR_THIN)
    print(f"  {title}")
    print(SEPARATOR_THIN)

def print_booking_summary(booking: dict) -> None:
    print_header("BOOKING SUMMARY")

    print(f"  Route        : {booking['origin']} -> {booking['destination']}")
    print(f"  Distance     : {booking['distance_km']} km")
    print(f"  Train Type   : {booking['train_type']}")
    print(f"  Travel Class : {booking['travel_class']}")
    print(f"  Travel Time  : {booking['travel_time']}")
    print(f"  Passengers   : {len(booking['passengers'])}")

    for i, p in enumerate(booking["passengers"], 1):
        print_section(f"Passenger {i} - {p['name']} (Age: {p['age']})")
        bd = p["fare_breakdown"]

        print(f"    Slab Fare        : INR {bd['step1']:>10.2f}")

        if bd["senior"]:
            print(f"    Senior Discount  : INR {bd['step2']:>10.2f}")
        else:
            print("    Senior Discount  : -")

        print(f"    Train Premium    : INR {bd['step3']:>10.2f}")
        print(f"    Class Premium    : INR {bd['step4']:>10.2f}")

        if bd["bag_fee"]:   # FIXED (was step5)
            print(f"    Baggage Fee      : INR {bd['bag_fee']:>10.2f}")

        print(f"    Surcharge        : INR {bd['surcharge']:>10.2f}")  # FIXED (was step6)
        print("    " + "-" * 36)
        print(f"    Total            : INR {bd['total']:>10.2f}")

    print("\n" + SEPARATOR_WIDE)
    print(f"  Subtotal   : INR {booking['subtotal']:>10.2f}")

    if booking.get("promo_message"):
        print(f"  {booking['promo_message']}")

    print(f"  Final Total: INR {booking['final_total']:>10.2f}")
    print(SEPARATOR_WIDE)

    print("\n  Thanks for booking!")
    print(SEPARATOR_WIDE)
