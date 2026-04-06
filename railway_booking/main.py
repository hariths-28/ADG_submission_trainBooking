from routes import *
from fare import *
from display import *
from input_helpers import *


def select_route():
    print_header("STEP 1 — SELECT ROUTE")

    print_numbered_menu(ALL_CITIES, "Select your departure city:")
    i = get_int_in_range("\n  Enter city number: ", 1, len(ALL_CITIES))
    origin = ALL_CITIES[i - 1]

    dests = get_available_destinations(origin)
    if not dests:
        print(f"\n  No routes from {origin}")
        exit()

    print_numbered_menu(dests, f"Select destination from {origin}:")
    j = get_int_in_range("\n  Enter city number: ", 1, len(dests))
    dest = dests[j - 1]

    dist = get_distance(origin, dest)
    print(f"\n  Selected: {origin} -> {dest} ({dist} km)")
    return origin, dest, dist


def select_train_type():
    print_header("STEP 2 — SELECT TRAIN TYPE")

    names = list(TRAIN_TYPES.keys())
    opts = [f"{n} ({TRAIN_TYPES[n]} km/hr)" for n in names]
    print_numbered_menu(opts)

    i = get_int_in_range("\n  Enter choice: ", 1, len(names))
    t = names[i - 1]

    print(f"\n  Selected: {t}")
    return t


def select_travel_class():
    print_header("STEP 3 — SELECT CLASS")

    names = list(TRAVEL_CLASSES.keys())
    opts = [
        f"{n} ({TRAVEL_CLASSES[n][0]}x, {TRAVEL_CLASSES[n][1]}kg)"
        for n in names
    ]
    print_numbered_menu(opts)

    i = get_int_in_range("\n  Enter choice: ", 1, len(names))
    c = names[i - 1]

    print(f"\n  Selected: {c}")
    return c


def collect_passenger(num, travel_class, free_bag):
    print_header(f"PASSENGER {num}")

    name = get_non_empty_string(f"  Name: ")
    age = get_int_in_range(f"  Age: ", 1, 120)

    print(f"\n  Free baggage: {free_bag} kg")
    bag = get_positive_float("  Baggage (kg): ")

    return {"name": name, "age": age, "baggage_kg": bag}


def prompt_promo_code(subtotal):
    print_header("PROMO")
    print(f"  Subtotal: INR {subtotal:.2f}")

    code = get_optional_string("  Enter code (or Enter to skip): ")
    if not code:
        return subtotal, ""

    return apply_promo_code(subtotal, code)


def run_booking():
    print_header("RAILWAY TICKET BOOKING SYSTEM")
    print("  Welcome.\n")

    origin, dest, dist = select_route()
    train = select_train_type()
    cls = select_travel_class()

    print_header("STEP 4 — PASSENGERS")
    n = get_int_in_range("  Number of passengers (1–10): ", 1, 10)

    _, free_bag = TRAVEL_CLASSES[cls]
    passengers = []

    for i in range(1, n + 1):
        p = collect_passenger(i, cls, free_bag)

        fb = calculate_passenger_fare(
            dist,
            p["age"],
            train,
            cls,
            p["baggage_kg"],
        )

        p["fare_breakdown"] = fb
        passengers.append(p)

        print(f"\n  Fare for {p['name']}: INR {fb['total']:.2f}")

    subtotal = round(sum(p["fare_breakdown"]["total"] for p in passengers), 2)

    final, msg = prompt_promo_code(subtotal)
    if msg:
        print(f"\n  {msg}")

    time = calculate_travel_time(dist, train)

    booking = {
        "origin": origin,
        "destination": dest,
        "distance_km": dist,
        "train_type": train,
        "travel_class": cls,
        "travel_time": time,
        "passengers": passengers,
        "subtotal": subtotal,
        "promo_message": msg,
        "final_total": final,
    }

    print_booking_summary(booking)


if __name__ == "__main__":
    try:
        run_booking()
    except KeyboardInterrupt:
        print("\n\n  Cancelled.")
