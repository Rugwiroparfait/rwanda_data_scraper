from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

# Initialize Flask app
app = Flask(__name__)

# -------------------------------
# Database configuration
# -------------------------------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(BASE_DIR, "data.db")

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# -------------------------------
# Database model
# -------------------------------
class WeatherData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String(50), nullable=True)
    location = db.Column(db.String(100), nullable=True)
    rainfall_24h = db.Column(db.Float, nullable=True)
    rainfall_72h = db.Column(db.Float, nullable=True)
    temperature_avg = db.Column(db.Float, nullable=True)
    humidity_avg = db.Column(db.Float, nullable=True)
    pressure_avg = db.Column(db.Float, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# -------------------------------
# Simple route to verify setup
# -------------------------------
@app.route("/")
def home():
    return jsonify({"message": "Meteo Rwanda Scraper API is running 🚀"})


# -------------------------------
# Run the Flask app
# -------------------------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # Create tables if not exist
    app.run(debug=True)

