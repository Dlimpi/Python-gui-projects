# plane_practice.py
import random
from datetime import datetime, timedelta
from typing import Optional, Tuple

DESTINATIONS = {
    "lagos": {"duration_min": 60, "base_price": 40000},
    "abuja": {"duration_min": 50, "base_price": 35000},
}

CLASS_ROWS = {
    "first": range(1, 6),
    "business": range(6, 16),
    "economy": range(16, 51)
}

PET_POLICY = {
    "max_in_cabin_weight_kg": 8,
    "in_cabin_fee": 10000,
    "cargo_fee": 20000,
    "required_documents": ["Vaccination Certificate", "Owner ID", "Health Cert"]
}

SEATS_PER_ROW = 6


# ---------------------

def currency_format(n: int) -> str:
    """Return a human price like ₦40,000"""
    return f"₦{n:,}"


def parse_date_time_input(date_str: str, time_str: str) -> datetime:
    """Parse 'YYYY-MM-DD' and 'HH:MM' into a datetime object.
    Raises ValueError on bad format."""
    dt_str = f"{date_str.strip()} {time_str.strip()}"
    return datetime.strptime(dt_str, "%Y-%m-%d %H:%M")


def choose_seat_for_class(travel_class: str, occupied: set) -> Tuple[Optional[int], Optional[int]]:
    """Return (row, seat) not in occupied. Seat 1..6.
    If no seat available in class, returns (None, None)."""
    if travel_class not in CLASS_ROWS:
        return None, None

    rows = list(CLASS_ROWS[travel_class])
    # filter rows that have at least one free seat
    available_rows = []
    for r in rows:
        free = any((r, s) not in occupied for s in range(1, SEATS_PER_ROW + 1))
        if free:
            available_rows.append(r)

    if not available_rows:
        return None, None

    row = random.choice(available_rows)
    available_seats = [s for s in range(1, SEATS_PER_ROW + 1) if (row, s) not in occupied]
    seat = random.choice(available_seats)
    return row, seat


def simulate_weather_conditions(departure_dt: datetime) -> Optional[str]:
    """
    Deterministic weather for testing:
    - months 4..10 => 'heavy rain'
    - months 11,12,1,2 => 'harmattan dust'
    - else: None
    """
    month = departure_dt.month
    if 4 <= month <= 10:
        return "Heavy rain forecast (deterministic test rule)."
    if month in (11, 12, 1, 2):
        return "Harmattan dust / low visibility forecast (deterministic test rule)."
    return None


def check_country_no_fly(destination: str, departure_dt: datetime, rules: dict) -> Optional[str]:
    """
    Check weekday and exact-date blocks from rules dict.
    rules should be a dict with keys:
      - no_fly_weekdays: list of ints 0..6 (Monday..Sunday)
      - no_fly_dates: list of 'YYYY-MM-DD' strings
    Returns a message if blocked, otherwise None.
    """
    dest_rules = rules.get(destination)
    if not dest_rules:
        return None

    weekday = departure_dt.weekday()  # 0=Mon .. 6=Sun
    if weekday in dest_rules.get("no_fly_weekdays", []):
        return f"Flights to {destination} are not allowed on {departure_dt.strftime('%A')} by country rules."

    date_iso = departure_dt.strftime("%Y-%m-%d")
    if date_iso in dest_rules.get("no_fly_dates", []):
        return f"Flights to {destination} are blocked on {date_iso} by country regulation."

    return None


def handle_pet_flow() -> Optional[dict]:
    """
    Small interactive pet flow. Returns a dict with pet info if accepted,
    otherwise returns None.
    """
    q = input("Are you bringing a dog? (yes/no): ").strip().lower()
    if q != "yes":
        return None

    # get weight
    while True:
        w = input("Dog weight in kg (e.g. 6.5): ").strip()
        try:
            weight = float(w)
            if weight <= 0:
                print("Weight must be positive.")
                continue
            break
        except ValueError:
            print("Enter the weight as a number (e.g. 6.5).")

    # decide cabin vs cargo
    if weight <= PET_POLICY["max_in_cabin_weight_kg"]:
        cabin = input("Do you want the dog in-cabin? (yes/no): ").strip().lower()
        if cabin == "yes":
            pet_type = "in-cabin"
            fee = PET_POLICY["in_cabin_fee"]
        else:
            pet_type = "cargo"
            fee = PET_POLICY["cargo_fee"]
    else:
        print("Dog too large for in-cabin; it will travel as cargo.")
        pet_type = "cargo"
        fee = PET_POLICY["cargo_fee"]

    # documents
    print("Required documents:")
    for doc in PET_POLICY["required_documents"]:
        print(" -", doc)
    ok = input("Do you have the required documents? (yes/no): ").strip().lower()
    if ok != "yes":
        print("Cannot accept pet without required documents.")
        return None

    return {"type": pet_type, "weight_kg": weight, "fee": fee}


# ---------------
# Simple interactive main that uses the functions above
# ---------------
def main():
    print("=== Plane Practice ===")
    name = input("Name: ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()
    time = input("Time (HH:MM): ").strip()
    try:
        dep = parse_date_time_input(date, time)
    except ValueError as e:
        print("Bad date/time format.", e)
        return

    # deterministic weather check (for testing)
    w = simulate_weather_conditions(dep)
    if w:
        print("Cannot fly due to:", w)
        return

    # choose simple economy seat
    occupied = set()
    row, seat = choose_seat_for_class("economy", occupied)
    if row is None:
        print("No seats available in economy.")
        return

    # handle pet
    pet = handle_pet_flow()
    if pet:
        print("Pet accepted:", pet)
    else:
        print("No pet or pet not accepted.")

    print("Assigned seat -> Row:", row, "Seat:", seat)
    print("Price example:", currency_format(DESTINATIONS['lagos']['base_price']))


if __name__ == "__main__":
    main()
