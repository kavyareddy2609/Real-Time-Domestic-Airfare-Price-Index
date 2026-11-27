
# Real-Time Domestic Airfare Price Index (CPI Augmentation)

## Overview

The **Real-Time Domestic Airfare Price Index** is a web-based application designed to collect, analyse, and monitor domestic flight ticket prices across major Indian cities.

The project uses Python and the Google Flights search results API through SerpApi to retrieve airfare information. It stores collected flight data in a MySQL database and presents price statistics and visualisations through an interactive Flask web application.

The system aims to support airfare trend analysis and provide insights that may contribute to Consumer Price Index (CPI) augmentation.

## Key Features

- Search domestic flights between Indian cities.
- Retrieve flight details, including airline, flight number, departure, arrival, and ticket price.
- Collect airfare data across multiple domestic routes.
- Store flight records in a MySQL database.
- Calculate average airfare and a basic airfare price index.
- Track the number of airlines and routes covered.
- Visualise airfare trends using interactive charts.
- Compare average prices across airlines and routes.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| MySQL | Database management |
| SerpApi | Google Flights search data retrieval |
| HTML | Web page structure |
| CSS | Styling and responsive design |
| JavaScript | Interactive features and charts |
| Chart.js | Data visualisation |
| Pandas | Data analysis |

## Project Structure

```text
airfare_price_index/
│
├── analysis/
│   └── price_index.py
│
├── database/
│   └── db.py
│
├── scraper/
│   └── flight_scraper.py
│
├── static/
│   ├── style.css
│   ├── script.js
│   └── welcome-banner.png
│
├── templates/
│   └── index.html
│
├── app.py
├── collect_prices.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kavyareddy2609/Real-Time-Domestic-Airfare-Price-Index.git
```

### 2. Navigate to the Project Directory

```bash
cd Real-Time-Domestic-Airfare-Price-Index
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API Key

Create a `.env` file in the project root:

```text
SERPAPI_KEY=your_serpapi_api_key
```

Replace the placeholder with your own SerpApi key.

### 6. Configure MySQL

- Start MySQL using XAMPP or another MySQL server.
- Create a database named `airfare_db`.
- Create the required `flight_records` table using the project database schema.
- Update database connection settings in `database/db.py` if necessary.

### 7. Run the Application

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Data Collection

To collect airfare information across the configured domestic routes, run:

```bash
python collect_prices.py
```

The collector searches the configured routes and saves retrieved flight records in MySQL.

Data retrieval depends on the availability of Google Flights search results and the SerpApi service. Results represent search snapshots rather than a continuous live feed.

## Airfare Price Index

The application calculates a basic airfare price index using the following formula:

**Airfare Price Index = (Average Airfare / Base Price) × 100**

The current implementation uses the minimum recorded fare as the base price. This is a preliminary analytical measure and not an official CPI calculation.

## Future Enhancements

- Expand coverage to more domestic routes and airlines.
- Build a longer-term airfare historical dataset.
- Improve index methodology using fixed-base and weighted calculations.
- Add route-wise and date-wise price comparisons.
- Introduce automated periodic data collection.
- Deploy the application on a cloud platform.

## Author

**Parapati Kavya**

GitHub: [kavyareddy2609](https://github.com/kavyareddy2609)

---

*Developed as a project exploring domestic airfare data collection, price analysis, and CPI augmentation.*
