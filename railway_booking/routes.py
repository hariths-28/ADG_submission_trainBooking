# routes.py

ROUTE_DISTANCES = {
    frozenset({"New Delhi", "Mumbai"}): 1460,
    frozenset({"New Delhi", "Kolkata"}): 1525,
    frozenset({"New Delhi", "Chennai"}): 2200,
    frozenset({"New Delhi", "Hyderabad"}): 1670,
    frozenset({"Mumbai", "Kolkata"}): 1970,
    frozenset({"Mumbai", "Chennai"}): 1300,
    frozenset({"Mumbai", "Hyderabad"}): 711,
    frozenset({"Kolkata", "Chennai"}): 1200,
    frozenset({"Kolkata", "Hyderabad"}): 1600,
    frozenset({"Chennai", "Hyderabad"}): 633,
}

ALL_CITIES = sorted({c for pair in ROUTE_DISTANCES for c in pair})

TRAIN_TYPES = {
    "Superfast": 120,
    "Express": 110,
    "Fast Passenger": 90,
}

TRAIN_PREMIUMS = {
    "Superfast": 1.5,
    "Express": 1.25,
    "Fast Passenger": 1.0,
}

TRAIN_SURCHARGES = {
    "Superfast": 100,
    "Express": 50,
    "Fast Passenger": 0,
}

TRAVEL_CLASSES = {
    "Sleeper": (1.0, 20),
    "AC 3-Tier": (1.5, 30),
    "AC 2-Tier": (2.0, 40),
}

PROMO_CODES = {
    "ADG20": ("percent", 20.0),
    "WINTER500": ("flat", 500.0),
}

FARE_SLABS = [
    (100, 1.0),
    (300, 0.8),
    (None, 0.6),
]

BASE_FARE = 100.0
SENIOR_CITIZEN_AGE = 60
SENIOR_CITIZEN_DISCOUNT = 0.4
EXCESS_BAGGAGE_RATE = 15.0


def get_distance(origin, destination):
    return ROUTE_DISTANCES.get(frozenset({origin, destination}))


def get_available_destinations(origin):
    res = []
    for pair in ROUTE_DISTANCES:
        if origin in pair:
            for city in pair:
                if city != origin:
                    res.append(city)
    return sorted(res)
