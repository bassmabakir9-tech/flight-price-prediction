from fastapi import FastAPI
import pickle
import json
import numpy as np

# ------- Charger le modèle -------
model = pickle.load(open("flight_price_model.pkl", "rb"))

# ------- Charger la liste des features -------
with open("features.json", "r") as f:
    feature_names = json.load(f)   # ici c'est une LISTE

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Flight Price Prediction API is running!"}


@app.post("/predict")
def predict(data: dict):
    """
    data = dictionnaire JSON : {"flight": 1234, "duration": 1.2, ...}
    Toutes les features NON fournies seront mises à 0.
    """

    values = []
    for feature in feature_names:
        # si la feature n'est pas dans le JSON, on met 0 par défaut
        value = data.get(feature, 0)
        values.append(value)

    X = np.array([values])
    prediction = model.predict(X)[0]

    return {"predicted_price": float(prediction)}
