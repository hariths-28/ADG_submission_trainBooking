from routes import *


def calculate_slab_fare(distance_km: int) -> float:
    fare = BASE_FARE
    remaining = distance_km
    prev = 0

    for limit, rate in FARE_SLABS:
        if remaining <= 0:
            break

        if limit is None:
            km = remaining
        else:
            km = min(remaining, limit - prev)

        fare += km * rate
        remaining -= km

        if limit is not None:
            prev = limit

    return fare


def apply_senior_discount(fare: float, age: int) -> float:
    if age > SENIOR_CITIZEN_AGE:
        fare *= (1 - SENIOR_CITIZEN_DISCOUNT)
    return fare


def apply_train_premium(fare: float, train_type: str) -> float:
    return fare * TRAIN_PREMIUMS[train_type]


def apply_class_premium(fare: float, travel_class: str) -> float:
    mult, _ = TRAVEL_CLASSES[travel_class]
    return fare * mult


def calculate_excess_baggage_fee(baggage_kg: float, travel_class: str) -> float:
    _, free = TRAVEL_CLASSES[travel_class]
    extra = baggage_kg - free
    if extra < 0:
        extra = 0
    return extra * EXCESS_BAGGAGE_RATE


def apply_flat_surcharge(fare: float, train_type: str) -> float:
    return fare + TRAIN_SURCHARGES[train_type]


def calculate_passenger_fare(distance_km, age, train_type, travel_class, baggage_kg):
    s1 = calculate_slab_fare(distance_km)
    s2 = apply_senior_discount(s1, age)
    s3 = apply_train_premium(s2, train_type)
    s4 = apply_class_premium(s3, travel_class)

    bag_fee = calculate_excess_baggage_fee(baggage_kg, travel_class)
    s5 = s4 + bag_fee

    total = apply_flat_surcharge(s5, train_type)

    return {
        "step1": round(s1, 2),
        "step2": round(s2, 2),
        "senior": age > SENIOR_CITIZEN_AGE,
        "step3": round(s3, 2),
        "step4": round(s4, 2),
        "bag_fee": round(bag_fee, 2),
        "step5": round(s5, 2),
        "surcharge": TRAIN_SURCHARGES[train_type],
        "total": round(total, 2),
    }


def calculate_travel_time(distance_km: int, train_type: str) -> str:
    from routes import TRAIN_TYPES

    speed = TRAIN_TYPES[train_type]
    mins = round((distance_km / speed) * 60)
    h, m = divmod(mins, 60)
    return f"{h} hrs {m:02d} mins"


def apply_promo_code(subtotal: float, code: str):
    code = code.strip().upper()

    if code not in PROMO_CODES:
        return subtotal, f"{code} not valid"

    typ, val = PROMO_CODES[code]

    if typ == "percent":
        disc = round(subtotal * val / 100, 2)
        final = round(subtotal - disc, 2)
        msg = f"{code} applied ({val}% off)"
    else:
        disc = min(val, subtotal)
        final = round(subtotal - disc, 2)
        msg = f"{code} applied (−{disc})"

    return final, msg
