# Railway Ticket Booking System

A modular, interactive command-line Railway Ticket Booking System built in Python.

---

## Project Structure

```
railway_booking/
├── main.py           # System driver & user-facing interface (coordinator only)
├── routes.py         # All static route/distance data & train/class configs
├── fare.py           # All mathematical operations & 6-step fare logic
├── display.py        # All terminal output formatting
├── input_helpers.py  # Robust, crash-proof input validation utilities
└── README.md
```

---

## How to Run

> **Requires Python 3.10 or later** (uses `int | None` union type hint syntax).

```bash
cd railway_booking
python main.py
```

No external packages are needed — the system uses only the Python standard library.

---

## Features

- **10 bidirectional routes** across 5 major Indian cities
- **3 train types**: Superfast, Express, Fast Passenger (with speed-based travel time)
- **3 travel classes**: Sleeper, AC 3-Tier, AC 2-Tier (with fare multipliers & baggage allowances)
- **6-step per-passenger fare calculation**:
  1. Distance-based slab fare + INR 100 base
  2. Senior citizen discount (40% off for age > 60)
  3. Train type premium multiplier
  4. Travel class premium multiplier
  5. Excess baggage penalty (INR 15/kg over free allowance)
  6. Flat per-passenger surcharge by train type
- **Promo codes**: `ADG20` (20% off), `WINTER500` (flat INR 500 off, floor = 0)
- **Full error handling**: invalid inputs, out-of-range selections, negative values

---

## Promo Codes

| Code       | Discount                                      |
|------------|-----------------------------------------------|
| ADG20      | 20% off the subtotal                          |
| WINTER500  | Flat INR 500 off (total cannot go below zero) |

---

## Architectural Notes

- `main.py` is a **pure coordinator** — zero maths, zero static data.
- All calculations are isolated in `fare.py` as stateless functions.
- All route/config data lives in `routes.py` as module-level constants.
- `display.py` handles all print formatting independently.
- `input_helpers.py` provides looping validated input functions used across the app.
