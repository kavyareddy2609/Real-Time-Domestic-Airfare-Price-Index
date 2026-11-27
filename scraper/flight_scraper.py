
import os
import sys
import requests

from dotenv import load_dotenv

# Locate the main project folder
project_root = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.insert(0, project_root)

from database.db import save_flight

# Load API key from .env
load_dotenv(os.path.join(project_root, ".env"))

API_KEY = os.getenv("SERPAPI_KEY")


def search_flights(source, destination, departure_date):

    if not API_KEY:
        print("API key not found. Check your .env file.")
        return []

    params = {
        "engine": "google_flights",
        "departure_id": source,
        "arrival_id": destination,
        "outbound_date": departure_date,
        "type": "2",
        "currency": "INR",
        "gl": "in",
        "hl": "en",
        "api_key": API_KEY
    }

    try:
        response = requests.get(
            "https://serpapi.com/search",
            params=params,
            timeout=120
        )

        response.raise_for_status()
        data = response.json()

        if "error" in data:
            print("API Error:", data["error"])
            return []

        flights = (
            data.get("best_flights", [])
            + data.get("other_flights", [])
        )

        print("Flight search successful!")
        print("Total flights found:", len(flights))

        for flight in flights:

            if flight.get("flights"):

                details = flight["flights"][0]

                departure = details.get("departure_airport") or {}
                arrival = details.get("arrival_airport") or {}

                print("\n----------------------")
                print("Airline:", details.get("airline", "Unknown"))
                print("Flight:", details.get("flight_number", "Unknown"))
                print("Departure:", departure.get("time", "Unknown"))
                print("Arrival:", arrival.get("time", "Unknown"))
                print("Price: ₹", flight.get("price", "Unavailable"))

                save_flight(
                    details.get("airline", "Unknown"),
                    details.get("flight_number", "Unknown"),
                    source,
                    destination,
                    departure_date,
                    departure.get("time"),
                    arrival.get("time"),
                    flight.get("price")
                )

        return flights

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
        return []


if __name__ == "__main__":
    search_flights("HYD", "DEL", "2026-12-15")
