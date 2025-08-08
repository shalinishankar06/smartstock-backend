from flask import Flask, request, jsonify
from prophet import Prophet
import pandas as pd
from datetime import datetime, timedelta
from flask_cors import CORS


app = Flask(__name__)
CORS(app)

# --- Endpoint 1: Demand Forecast ---
@app.route('/predict', methods=['GET'])
def predict():
    product = request.args.get('product')
    if not product:
        return jsonify({'error': 'Please provide product name, e.g., ?product=milk'}), 400

    df = pd.read_csv('sales_data.csv')
    df = df[df['product'] == product]

    if df.empty:
        return jsonify({'error': f'No sales data for {product}'}), 404

    df = df[['date', 'sold_units']]
    df.rename(columns={'date': 'ds', 'sold_units': 'y'}, inplace=True)
    df['ds'] = pd.to_datetime(df['ds'])

    m = Prophet()
    m.fit(df)

    future = m.make_future_dataframe(periods=7)
    forecast = m.predict(future)

    forecast = forecast[['ds', 'yhat']].tail(7)

    forecast['ds'] = forecast['ds'].dt.strftime('%Y-%m-%d')
    forecast['yhat'] = forecast['yhat'].round(2)

    result = forecast.to_dict(orient='records')

    return jsonify({'product': product, 'forecast': result})

# --- Endpoint 2: Expiry Check ---
@app.route('/check_expiry', methods=['GET'])
def check_expiry():
    df = pd.read_csv('product_data.csv')
    df['expiry_date'] = pd.to_datetime(df['expiry_date'])

    today = datetime.today()
    next_week = today + timedelta(days=7)

    expiring = df[df['expiry_date'].between(today, next_week)]

    result = expiring.to_dict(orient='records')

    return jsonify({'expiring_soon': result})

if __name__ == '__main__':
    app.run()

