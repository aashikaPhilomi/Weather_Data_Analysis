from flask import Flask, jsonify


app = Flask(__name__)



@app.route("/weather_db")

def get_weather():

    data = db.fetch_data()

    return jsonify(data)

if __name__ == "__main__":
    # app.run(debug=True)
    app.run(host="0.0.0.0", port=5000, debug=True)










from weather_app.extract import ExtractWeather
from app.extract import ExtractWeather
from app.transform import TransformWeather
from app.validate import ValidateWeather
from app.database import DatabaseManager

API_KEY = "ExtractWeather"

cities = ["Chennai", "Mumbai", "Delhi"]

extractor = ExtractWeather(API_KEY)

transformer = TransformWeather()

validator = ValidateWeather()

db = DatabaseManager()

db.create_table()

for city in cities:

    raw_data = extractor.fetch_weather(city)

    df = transformer.clean_data(raw_data)

    if validator.validate(df):

        db.insert_data(df)

        print("ETL Completed")