from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# URL de ton endpoint FastAPI
FASTAPI_URL = "http://127.0.0.1:8000/predict"


@app.route("/", methods=["GET", "POST"])
def index():
    predicted_price = None
    error = None

    if request.method == "POST":
        try:
            # 1. Récupérer les valeurs du formulaire
            flight = int(request.form["flight"])
            duration = float(request.form["duration"])
            days_left = int(request.form["days_left"])
            airline = request.form["airline"]
            source_city = request.form["source_city"]
            destination_city = request.form["destination_city"]
            travel_class = request.form["travel_class"]

            # 2. Construire le JSON à envoyer à FastAPI
            payload = {
                "flight": flight,
                "duration": duration,
                "days_left": days_left,
                f"airline_{airline}": 1,
                f"source_city_{source_city}": 1,
                f"destination_city_{destination_city}": 1,
                f"class_{travel_class}": 1,
            }

            # 3. Appeler l'API FastAPI
            response = requests.post(FASTAPI_URL, json=payload, timeout=5)
            response.raise_for_status()

            data = response.json()
            predicted_price = data.get("predicted_price")

        except Exception as e:
            error = f"Erreur : {e}"

    # 4. Afficher la page HTML
    return render_template("index.html",
                           predicted_price=predicted_price,
                           error=error)


if __name__ == "__main__":
    # Flask tourne sur port 5000 par défaut
    app.run(debug=True)
