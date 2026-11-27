
from datetime import datetime, timedelta

from scraper.flight_scraper import search_flights


# Domestic routes to track
routes = [
    ("HYD", "DEL"),
    ("HYD", "BOM"),
    ("HYD", "BLR"),
    ("DEL", "BOM"),
    ("DEL", "BLR"),
    ("BOM", "BLR")
]


def collect_all_routes():

    departure_date = (
        datetime.now() + timedelta(days=30)
    ).strftime("%Y-%m-%d")

    print("\n================================")
    print("INDIA AIRFARE PRICE COLLECTION")
    print("Collection time:", datetime.now())
    print("Departure date:", departure_date)
    print("================================")

    for source, destination in routes:

        print(f"\nCollecting: {source} to {destination}")

        search_flights(
            source,
            destination,
            departure_date
        )

    print("\nAll route searches completed!")


if __name__ == "__main__":
    collect_all_routes()
