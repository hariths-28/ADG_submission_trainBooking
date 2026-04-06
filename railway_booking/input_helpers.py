# input_helpers.py

def get_int_in_range(prompt, min_val, max_val):
    while True:
        raw = input(prompt).strip()

        if not raw.lstrip("-").isdigit():
            print(f"  Invalid input. Enter a number between {min_val} and {max_val}.")
            continue

        val = int(raw)

        if min_val <= val <= max_val:
            return val

        print(f"  Must be between {min_val} and {max_val}.")


def get_positive_float(prompt):
    while True:
        raw = input(prompt).strip()

        try:
            val = float(raw)
        except:
            print("  Enter a valid number.")
            continue

        if val > 0:
            return val

        print("  Must be > 0.")


def get_non_empty_string(prompt):
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("  Can't be empty.")


def get_optional_string(prompt):
    return input(prompt).strip()
