
import os
import sys
import pandas as pd

# Locate the main project folder
project_root = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

sys.path.insert(0, project_root)

from database.db import get_connection


def calculate_price_index(prices):

    if not prices:
        print("No flight prices available.")
        return None

    average_price = sum(prices) / len(prices)

    base_price = min(prices)

    price_index = (average_price / base_price) * 100

    return round(price_index, 2)


def get_flight_prices():

    connection = get_connection()

    if connection is None:
        return []

    try:
        query = "SELECT price FROM flight_records"
        dataframe = pd.read_sql(query, connection)

        return dataframe["price"].dropna().tolist()

    except Exception as error:
        print("Error retrieving flight prices:", error)
        return []

    finally:
        connection.close()


if __name__ == "__main__":

    prices = get_flight_prices()

    if prices:

        average_price = sum(prices) / len(prices)

        index = calculate_price_index(prices)

        print("\n----- AIRFARE PRICE INDEX -----")
        print("Total Flight Records:", len(prices))
        print("Average Airfare Price: ₹", round(average_price, 2))
        print("Base Price: ₹", min(prices))
        print("Airfare Price Index:", index)

    else:
        print("No flight records found in database.")
