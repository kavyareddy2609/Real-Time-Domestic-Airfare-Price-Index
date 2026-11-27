
import mysql.connector


def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="airfare_db"
        )

        if connection.is_connected():
            print("Database connected successfully!")

        return connection

    except mysql.connector.Error as error:
        print("Database connection failed:", error)
        return None


def save_flight(airline, flight_number, source, destination,
                departure_date, departure_time, arrival_time, price):

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO flight_records
            (airline, flight_number, source, destination,
             departure_date, departure_time, arrival_time, price)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            airline, flight_number, source, destination,
            departure_date, departure_time, arrival_time, price
        ))

        connection.commit()
        print("Flight record saved successfully!")

    except mysql.connector.Error as error:
        print("Error saving flight:", error)

    finally:
        cursor.close()
        connection.close()


def get_dashboard_statistics():

    connection = get_connection()

    if connection is None:
        return {}

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                AVG(price) AS average_price,
                COUNT(DISTINCT airline) AS airlines_tracked,
                COUNT(DISTINCT CONCAT(source, '-', destination))
                    AS routes_covered
            FROM flight_records
        """)

        statistics = cursor.fetchone()

        cursor.execute("""
            SELECT MIN(price) AS base_price
            FROM flight_records
        """)

        base_result = cursor.fetchone()
        base_price = base_result["base_price"]

        average_price = statistics["average_price"]

        if average_price is not None and base_price:
            price_index = round(
                (float(average_price) / float(base_price)) * 100, 2
            )
        else:
            price_index = 0

        return {
            "average_price": round(float(average_price), 2)
                if average_price is not None else 0,
            "price_index": price_index,
            "airlines_tracked": statistics["airlines_tracked"],
            "routes_covered": statistics["routes_covered"]
        }

    except mysql.connector.Error as error:
        print("Dashboard statistics error:", error)
        return {}

    finally:
        cursor.close()
        connection.close()


def get_chart_data():

    connection = get_connection()

    if connection is None:
        return {
            "trend": [],
            "airlines": [],
            "routes": []
        }

    cursor = connection.cursor(dictionary=True)

    try:
        # 1. Average fare collected over time
        cursor.execute("""
            SELECT
                DATE_FORMAT(collected_at, '%Y-%m-%d %H:%i')
                    AS collection_time,
                ROUND(AVG(price), 2) AS average_price
            FROM flight_records
            GROUP BY collection_time
            ORDER BY collection_time
        """)

        trend = cursor.fetchall()

        # 2. Average price by airline
        cursor.execute("""
            SELECT
                airline,
                ROUND(AVG(price), 2) AS average_price
            FROM flight_records
            GROUP BY airline
            ORDER BY average_price
        """)

        airlines = cursor.fetchall()

        # 3. Average price by route
        cursor.execute("""
            SELECT
                CONCAT(source, ' - ', destination) AS route,
                ROUND(AVG(price), 2) AS average_price
            FROM flight_records
            GROUP BY source, destination
            ORDER BY average_price
        """)

        routes = cursor.fetchall()

        return {
            "trend": trend,
            "airlines": airlines,
            "routes": routes
        }

    except mysql.connector.Error as error:
        print("Chart data error:", error)

        return {
            "trend": [],
            "airlines": [],
            "routes": []
        }

    finally:
        cursor.close()
        connection.close()
