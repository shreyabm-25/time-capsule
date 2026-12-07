from datetime import datetime, date
from capsule import Capsule, DATE_FORMAT, load_capsules, save_capsules


FILEPATH = "capsules.json"


def find_capsule(capsules: list, title: str):
    """Search for a capsule by title (case-insensitive)."""
    for cap in capsules:
        if cap.title.lower() == title.strip().lower():
            return cap
    return None


def main():
    capsules = load_capsules(FILEPATH)

    while True:
        print("\n===== TIME CAPSULE =====")
        print("1. Create a capsule")
        print("2. View all capsules")
        print("3. Open a capsule")
        print("4. Next capsule to unlock")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: ").strip())
        except ValueError:
            print("Invalid choice. Please enter a number from 1 to 5.")
            continue

        if choice == 1:
            title = input("Enter title: ").strip()
            if not title:
                print("Error: Title cannot be empty.")
                continue
            if find_capsule(capsules, title) is not None:
                print("Error: A capsule with this title already exists.")
                continue

            message = input("Enter message: ").strip()
            date_str = input("Enter unlock date (DD-MM-YYYY): ").strip()

            try:
                unlock_date = datetime.strptime(date_str, DATE_FORMAT).date()
            except ValueError:
                print("Error: Invalid date format. Please use DD-MM-YYYY.")
                continue

            if unlock_date < date.today():
                print("Error: Unlock date cannot be in the past.")
                continue

            capsules.append(Capsule(title, message, unlock_date))
            save_capsules(FILEPATH, capsules)
            print("Capsule sealed.")

        elif choice == 2:
            if not capsules:
                print("\nNo capsules found.")
            else:
                print(f"\n{'Title':<28} {'Unlock Date':<14} {'Status'}")
                print("-" * 52)
                for cap in capsules:
                    print(
                        f"{cap.title:<28} "
                        f"{cap.unlock_date.strftime(DATE_FORMAT):<14} "
                        f"{cap.status()}"
                    )

        elif choice == 3:
            title = input("Enter title: ").strip()
            cap = find_capsule(capsules, title)
            if cap is None:
                print("Capsule not found.")
            elif cap.is_ready():
                print(f"\n--- {cap.title} ---")
                print(cap.message)
            else:
                print(f"This capsule is locked. Come back in {cap.days_remaining()} days.")

        elif choice == 4:
            locked = [cap for cap in capsules if not cap.is_ready()]
            if not locked:
                print("\nNo locked capsules remaining.")
            else:
                next_cap = min(locked, key=lambda c: c.unlock_date)
                print(f"\nNext capsule to unlock : {next_cap.title}")
                print(f"Unlock date            : {next_cap.unlock_date.strftime(DATE_FORMAT)}")
                print(f"Days remaining         : {next_cap.days_remaining()} days")

        elif choice == 5:
            save_capsules(FILEPATH, capsules)
            print("Capsules saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
