import sys
from src.manager import Manager
from src.models import Parameters


def display_settlement(apartment_key: str, year: int, month: int) -> None:
    manager = Manager(Parameters())
    settlement = manager.get_settlement(apartment_key, year, month)
    if settlement is None:
        print(f"Nie znaleziono mieszkania: {apartment_key}")
        sys.exit(1)

    tenants_settlements = manager.create_tenants_settlements(settlement)

    print(
        f"Rozliczenie mieszkania {apartment_key} za {year}-{month:02d} "
        f"(suma: {settlement.total_due_pln:.2f} PLN):"
    )
    for ts in tenants_settlements:
        print(f"- {ts.tenant}: {ts.total_due_pln:.2f} PLN")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Uzycie: python main.py <apartment_key> <year> <month>")
        sys.exit(1)

    apartment_key = sys.argv[1]
    try:
        year = int(sys.argv[2])
        month = int(sys.argv[3])
    except ValueError:
        print("Blad: year oraz month musza byc liczbami calkowitymi.")
        sys.exit(1)

    try:
        display_settlement(apartment_key, year, month)
    except ValueError as e:
        print(f"Blad: {e}")
        sys.exit(1)