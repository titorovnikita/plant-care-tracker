import argparse
import json
from datetime import date, datetime, timedelta
from pathlib import Path

DEFAULT_DB = Path("plants.json")


def load_plants(db_path: Path) -> list[dict]:
    if not db_path.exists():
        return []
    with db_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_plants(db_path: Path, plants: list[dict]) -> None:
    with db_path.open("w", encoding="utf-8") as f:
        json.dump(plants, f, indent=2)


def add_plant(db_path: Path, name: str, medium: str, interval: int, light: str) -> None:
    plants = load_plants(db_path)
    today_str = date.today().isoformat()

    for plant in plants:
        if plant["name"].lower() == name.lower():
            print(f"Plant '{name}' already exists.")
            return

    plants.append({
        "name": name,
        "medium": medium,
        "interval_days": interval,
        "light_setup": light,
        "last_watered": today_str,
    })
    save_plants(db_path, plants)
    print(f"Added '{name}' ({medium}, every {interval} days).")


def water_plant(db_path: Path, name: str) -> None:
    plants = load_plants(db_path)
    today_str = date.today().isoformat()

    for plant in plants:
        if plant["name"].lower() == name.lower():
            plant["last_watered"] = today_str
            save_plants(db_path, plants)
            action = "Water refreshed" if plant["medium"] == "water" else "Watered"
            print(f"{action} for '{plant['name']}' on {today_str}.")
            return

    print(f"Plant '{name}' not found.")


def check_status(db_path: Path) -> None:
    plants = load_plants(db_path)
    if not plants:
        print("No plants tracked yet. Use 'add' to register your first plant.")
        return

    today = date.today()
    print(f"{'Plant':<22} | {'Medium':<10} | {'Next Due':<12} | {'Status'}")
    print("-" * 68)

    for plant in plants:
        last_date = datetime.strptime(plant["last_watered"], "%Y-%m-%d").date()
        due_date = last_date + timedelta(days=plant["interval_days"])
        days_left = (due_date - today).days

        if days_left < 0:
            status = f"OVERDUE by {abs(days_left)}d"
        elif days_left == 0:
            status = "DUE TODAY"
        else:
            status = f"In {days_left}d"

        print(f"{plant['name']:<22} | {plant['medium']:<10} | {due_date.isoformat():<12} | {status}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Track indoor plants and propagation schedules.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="Path to JSON storage file")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_cmd = subparsers.add_parser("add", help="Add a new plant")
    add_cmd.add_argument("name", type=str, help="Name of the plant")
    add_cmd.add_argument("--medium", choices=["soil", "water", "substrate"], default="soil", help="Growing medium")
    add_cmd.add_argument("--interval", type=int, default=7, help="Watering/refresh interval in days")
    add_cmd.add_argument("--light", type=str, default="Ambient", help="Lighting setup")

    water_cmd = subparsers.add_parser("water", help="Log watering or water refresh")
    water_cmd.add_argument("name", type=str, help="Name of the plant")

    subparsers.add_parser("status", help="Show care status for all plants")

    args = parser.parse_args()

    if args.command == "add":
        add_plant(args.db, args.name, args.medium, args.interval, args.light)
    elif args.command == "water":
        water_plant(args.db, args.name)
    elif args.command == "status":
        check_status(args.db)


if __name__ == "__main__":
    main()
