"""
api_supplychain.py
--------------------

This module implements a minimal REST API using Flask to serve the
provider summary data and revenue predictions for the supply chain
project.  It demonstrates how the analytics can be exposed as a
service.  To run this API, install Flask (e.g. `pip install flask`) and
execute this file.  The API will listen on port 5000 by default.

Endpoints:

* `GET /providers` – Returns the full provider summary as JSON.
* `GET /providers/<provider_name>` – Returns summary metrics for a
  specific provider (case sensitive).  Returns 404 if not found.
* `GET /predict?patients=<int>&avg_stay=<float>&avg_satisfaction=<float>&cost=<float>&inventory=<float>`
  – Predicts revenue (deals value) using the regression model given
  clinical and supply inputs.  Returns the predicted value in JSON.

Note: The model file `revenue_model.pkl` must exist in the same
directory.  You can generate it by running `etl_supplychain_analysis.py`.
"""

from flask import Flask, jsonify, request, abort
import pandas as pd
import numpy as np
import pickle


app = Flask(__name__)

# Load provider summary
try:
    provider_summary = pd.read_csv("provider_summary_supply.csv")
except FileNotFoundError:
    provider_summary = pd.DataFrame()

# Load regression model
try:
    with open("revenue_model.pkl", "rb") as f:
        revenue_model = pickle.load(f)
    model_loaded = True
except FileNotFoundError:
    revenue_model = None
    model_loaded = False


@app.route("/providers", methods=["GET"])
def get_providers():
    """Return list of all provider summary rows."""
    if provider_summary.empty:
        return jsonify({"error": "Provider summary not found"}), 404
    # Convert DataFrame to list of dicts
    records = provider_summary.to_dict(orient="records")
    return jsonify(records)


@app.route("/providers/<provider_name>", methods=["GET"])
def get_provider(provider_name):
    """Return summary metrics for a single provider."""
    if provider_summary.empty:
        return jsonify({"error": "Provider summary not found"}), 404
    df = provider_summary[provider_summary["provider_name"] == provider_name]
    if df.empty:
        return jsonify({"error": "Provider not found"}), 404
    return jsonify(df.iloc[0].to_dict())


@app.route("/predict", methods=["GET"])
def predict_revenue():
    """Predict revenue based on clinical and supply inputs."""
    if not model_loaded:
        return jsonify({"error": "Model not loaded"}), 500
    try:
        total_patients = float(request.args.get("patients", 0))
        avg_stay = float(request.args.get("avg_stay", 0))
        avg_satisfaction = float(request.args.get("avg_satisfaction", 0))
        total_estimated_cost = float(request.args.get("cost", 0))
        total_inventory_cost = float(request.args.get("inventory", 0))
    except ValueError:
        return jsonify({"error": "Invalid input parameters"}), 400
    X = np.array([[total_patients, avg_stay, avg_satisfaction, total_estimated_cost, total_inventory_cost]])
    # Predict
    predicted = revenue_model.predict(X)[0]
    return jsonify({"predicted_revenue": predicted})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)