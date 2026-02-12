from flask import Flask, render_template, request
import os
from openpyxl import Workbook, load_workbook

app = Flask(__name__)

# Aircraft data: speed (km/h) & fuel consumption (kg/h)
aircraft_data = {
    "Airbus A320": {"fuel": 2500, "speed": 840},
    "Boeing 737": {"fuel": 2600, "speed": 830},
    "Airbus A330": {"fuel": 5000, "speed": 870},
    "Boeing 787": {"fuel": 5600, "speed": 900},
    "Airbus A350": {"fuel": 5900, "speed": 905}
}
def save_to_excel(data):
    file_name = "fuel_results.xlsx"

    if not os.path.exists(file_name):
        wb = Workbook()
        ws = wb.active
        ws.append([
            "Aircraft", "Distance (km)", "Time (h)",
            "Fuel used (kg)", "Total cost"
        ])
        wb.save(file_name)

    wb = load_workbook(file_name)
    ws = wb.active
    ws.append([
        data["aircraft"],
        data["distance"],
        data["time"],
        data["fuel"],
        data["cost"]
    ])
    wb.save(file_name)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        # 1️⃣ Get user input
        aircraft = request.form["aircraft"]
        distance = float(request.form["distance"])      # km
        fuel_price = float(request.form["fuel_price"])  # price per kg

        # 2️⃣ Get aircraft parameters
        speed = aircraft_data[aircraft]["speed"]        # km/h
        fuel_per_hour = aircraft_data[aircraft]["fuel"] # kg/h

        # 3️⃣ Correct calculations
        time = distance / speed                         # hours
        fuel_used = fuel_per_hour * time                # kg
        total_cost = fuel_used * fuel_price             # money

        # 4️⃣ Result dictionary
        result = {
            "aircraft": aircraft,
            "distance": round(distance, 2),
            "time": round(time, 2),
            "fuel": round(fuel_used, 2),
            "cost": round(total_cost, 2)
        }
        save_to_excel(result)


    return render_template(
        "index.html",
        aircrafts=aircraft_data.keys(),
        result=result
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)


