
from flask import Flask, render_template, request, jsonify

from scraper.flight_scraper import search_flights
from database.db import get_dashboard_statistics, get_chart_data

app = Flask(__name__)


@app.route("/")
def home():

    statistics = get_dashboard_statistics()

    return render_template(
        "index.html",
        statistics=statistics
    )


@app.route("/search", methods=["POST"])
def search():

    source = request.form.get("source", "").strip().upper()
    destination = request.form.get("destination", "").strip().upper()
    departure_date = request.form.get("date", "").strip()

    if not source or not destination or not departure_date:
        return "Please enter all flight search details."

    if source == destination:
        return "Source and destination cannot be the same."

    flights = search_flights(
        source,
        destination,
        departure_date
    )

    statistics = get_dashboard_statistics()

    return render_template(
        "index.html",
        flights=flights,
        statistics=statistics,
        source=source,
        destination=destination,
        departure_date=departure_date
    )


@app.route("/chart-data")
def chart_data():

    data = get_chart_data()

    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)
