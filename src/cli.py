from datetime import date
import db

def optional_date(label: str) -> None | date:
    userDate = input(f"{label} (YYYY-MM-DD or just enter to skip): ").strip()
    if not userDate:
        return None
    return date.fromisoformat(userDate)

def list_trips_handle() -> None:
    trips = db.list_trips()
    if trips is None:
        print("No trips to be listed")
    else:
        for trip in trips:
            print(trip)

def create_trip_handle() -> None:
    name = input("\nEnter trip name: ").strip()
    if not name:
        print("Cannot be blank!")
    destination = input("\nEnter destination: ").strip()
    if not destination:
        print("Cannot be blank!")

    start = None
    end = None
    tripDecision = input("\nWould you like to add start and end dates? (Enter 1 for yes, 0 for no)").strip()
    if tripDecision == "1":
        start = optional_date("Enter start date")
        end = optional_date("Enter end date")

    tripID = db.create_trip(name, destination, start, end)
    print("Trip ID: ", tripID)


def main () -> None:
    while True:
        print("Welcome to beta trip logger! Select option by entering numbers below:\n")
        print("1. Create Trip\n2. List Trip\n3. Quit\n\n")
        userIN = input("Enter: ").strip()
        if userIN == "1":
            create_trip_handle()
        elif userIN == "2":
            list_trips_handle()
        elif userIN == "3":
            break
        else:
            print("invalid input")

if __name__ == "__main__":
    main()