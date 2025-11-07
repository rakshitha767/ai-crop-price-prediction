from flask import Flask, request, jsonify, render_template
import pandas as pd
import joblib
import json
import os

app = Flask(__name__)

# -------------------------
# Load dataset and model
# -------------------------
# Construct safe path to CSV
csv_path = os.path.join(os.path.dirname(__file__), 'data', 'combined_crop_prices.csv')
model_path = os.path.join(os.path.dirname(__file__), 'models', 'rf_crop_price_model.pkl')
translations_path = os.path.join(os.path.dirname(__file__), 'translations.json')

# Load dataset
try:
    df = pd.read_csv(csv_path)
except FileNotFoundError:
    raise RuntimeError("CSV file not found. Please ensure 'data/combined_crop_prices.csv' exists.")

# Normalize strings
df['district'] = df['district'].str.strip().str.lower()
df['commodity'] = df['commodity'].str.strip().str.lower()
df['variety'] = df['variety'].str.strip().str.lower()

# Remove invalid rows
df = df[df['district'] != 'data']

# Encode categorical variables
commodity_mapping = {c: i for i, c in enumerate(sorted(df['commodity'].unique()))}
variety_mapping = {v: i for i, v in enumerate(sorted(df['variety'].unique()))}
district_mapping = {d: i for i, d in enumerate(sorted(df['district'].unique()))}

# Load trained model
try:
    model = joblib.load(model_path)
except FileNotFoundError:
    raise RuntimeError("Model file not found. Please ensure 'models/rf_crop_price_model.pkl' exists.")

# Load translations
try:
    with open(translations_path, encoding="utf-8") as f:
        translations = json.load(f)
except FileNotFoundError:
    translations = {}

# -------------------------
# Routes
# -------------------------
@app.route("/")
def home():
    districts_list = sorted(df['district'].str.title().unique())
    commodities_list = sorted(df['commodity'].str.title().unique())
    varieties_list = sorted(df['variety'].str.title().unique())
    return render_template(
        "index.html",
        districts=districts_list,
        commodities=commodities_list,
        varieties=varieties_list
    )

@app.route("/translations")
def get_translations():
    return jsonify(translations)

@app.route("/data_info")
def data_info():
    return jsonify({
        "districts": [d.title() for d in district_mapping.keys()],
        "commodities": [c.title() for c in commodity_mapping.keys()],
        "varieties": [v.title() for v in variety_mapping.keys()]
    })

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        required_keys = {'district', 'commodity', 'variety', 'date'}
        if not required_keys.issubset(data.keys()):
            return jsonify({"error": "Missing required input fields"}), 400

        # Normalize inputs
        district = data['district'].strip().lower()
        commodity = data['commodity'].strip().lower()
        variety = data['variety'].strip().lower()

        # Validate values
        if district not in district_mapping:
            return jsonify({"error": f"Unknown district: {district}"}), 400
        if commodity not in commodity_mapping:
            return jsonify({"error": f"Unknown commodity: {commodity}"}), 400
        if variety not in variety_mapping:
            return jsonify({"error": f"Unknown variety: {variety}"}), 400

        # Convert date to ordinal
        try:
            date_numeric = pd.to_datetime(data['date'], dayfirst=True).toordinal()
        except Exception:
            return jsonify({"error": "Invalid date format. Use DD/MM/YYYY"}), 400

        # Encode inputs
        commodity_encoded = commodity_mapping[commodity]
        variety_encoded = variety_mapping[variety]
        district_encoded = district_mapping[district]

        # Predict for selected district
        X_input = pd.DataFrame([{
            "commodity_encoded": commodity_encoded,
            "variety_encoded": variety_encoded,
            "district_encoded": district_encoded,
            "date_numeric": date_numeric
        }])
        predicted_price_selected = float(model.predict(X_input)[0])

        # Predict for all districts
        all_districts_predictions = {}
        for d, d_code in district_mapping.items():
            X_all = pd.DataFrame([{
                "commodity_encoded": commodity_encoded,
                "variety_encoded": variety_encoded,
                "district_encoded": d_code,
                "date_numeric": date_numeric
            }])
            all_districts_predictions[d.title()] = float(model.predict(X_all)[0])

        # Historical prices
        hist_df = df[
            (df['district'] == district) &
            (df['commodity'] == commodity) &
            (df['variety'] == variety)
        ]
        historical_prices = [
            {"date": d, "price": float(p)}
            for d, p in zip(hist_df['arrival_date'], hist_df['modal_price'])
     
     
     
        ]

        return jsonify({
            "predicted_price_selected_district": predicted_price_selected,
            "predicted_price_all_districts": all_districts_predictions,
            "historical_prices": historical_prices
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -------------------------
if __name__ == "__main__":
    app.run(debug=True)