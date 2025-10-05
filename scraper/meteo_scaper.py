import requests
from bs4 import BeautifulSoup
from datetime import datetime
import sys
import os

# Add parent directory to Python path to import app module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import db, WeatherData


def scrape_meteo_rwanda():
    """
    Scrape weather data from Meteo Rwanda and store it in the database.
    Missing values are stored as None (null).
    """

    url = "https://www.meteorwanda.gov.rw/home"
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        print(f"❌ Failed to fetch data. Status code: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    # Placeholder parsing (because the site structure may vary)
    # Example: scraping today's summary data or recent updates section
    data_entries = []

    # Attempt to find any weather data blocks
    weather_sections = soup.find_all("div", class_="weather-block")

    for section in weather_sections:
        location = section.find("h3")
        rainfall = section.find("span", class_="rainfall")
        temperature = section.find("span", class_="temperature")
        humidity = section.find("span", class_="humidity")

        # Extract values safely (None if missing)
        location = location.text.strip() if location else None
        rainfall_24h = float(rainfall.text.strip().replace("mm", "")) if rainfall else None
        temperature_avg = float(temperature.text.strip().replace("°C", "")) if temperature else None
        humidity_avg = float(humidity.text.strip().replace("%", "")) if humidity else None

        data_entries.append({
            "date": datetime.now().strftime("%Y-%m-%d"),
            "location": location,
            "rainfall_24h": rainfall_24h,
            "rainfall_72h": None,  # Meteo Rwanda might not show this directly
            "temperature_avg": temperature_avg,
            "humidity_avg": humidity_avg,
            "pressure_avg": None
        })

    if not data_entries:
        print("⚠️ No data found — structure may have changed or site is dynamic.")
        return

    # Save data to the database
    for entry in data_entries:
        record = WeatherData(**entry)
        db.session.add(record)

    db.session.commit()
    print(f"✅ Saved {len(data_entries)} new records to the database.")


if __name__ == "__main__":
    from app import app
    with app.app_context():
        scrape_meteo_rwanda()

