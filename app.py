import pickle
from flask import Flask, render_template, request

app = Flask(__name__)
model = pickle.load(open("crop_model.pkl", "rb"))

soil_map = {
    "Loamy": 0,
    "Sandy": 1,
    "Clay": 2
}



@app.route("/")
def home():
    return render_template("index.html")

@app.route("/crop", methods=["GET", "POST"])
def crop():

    prediction = ""

    if request.method == "POST":

        soil = request.form["soil"]
        rainfall = float(request.form["rainfall"])
        temperature = float(request.form["temperature"])

        result = model.predict(
            [[soil_map[soil], rainfall, temperature]]
        )

        prediction = result[0]

    return render_template(
        "crop.html",
        prediction=prediction
    )

@app.route("/water", methods=["GET","POST"])
def water():

    water_needed = ""

    if request.method == "POST":

        area = float(request.form["area"])

        water_needed = area * 5000

    return render_template(
        "water.html",
        water=water_needed
    )

@app.route("/disaster", methods=["GET","POST"])
def disaster():

    risk = ""

    if request.method == "POST":

        rainfall = float(request.form["rainfall"])
        temperature = float(request.form["temperature"])

        if rainfall > 200:
            risk = "🌊 Flood Risk"

        elif rainfall < 50:
            risk = "🔥 Drought Risk"

        elif temperature > 40:
            risk = "☀️ Heatwave Risk"

        else:
            risk = "✅ Low Risk"

    return render_template(
        "disaster.html",
        risk=risk
    )

@app.route("/income", methods=["GET", "POST"])
def income():

    income = None

    if request.method == "POST":

        crop = request.form["crop"]
        yield_amount = float(request.form["yield"])
        price = float(request.form["price"])

        income = yield_amount * price

    return render_template(
        "income.html",
        crop=crop if request.method == "POST" else "",
        income=income
    )

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/weather")
def weather():
    return render_template("weather.html")

@app.route("/login")
def login():
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True)