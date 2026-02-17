from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd
import os

app = Flask(__name__)

# Load models
MODEL_DIR = os.path.join(os.path.dirname(__file__), '..', 'models')
xgb_model = joblib.load(os.path.join(MODEL_DIR, 'xgb_model.pkl'))
rf_model = joblib.load(os.path.join(MODEL_DIR, 'rf_model.pkl'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        features = pd.DataFrame([{
            'hour': data['hour'],
            'day_of_week': data['day_of_week'],
            'month': data['month'],
            'is_holiday': data.get('is_holiday', 0),
            'lag_1': data['lag_1'],
            'lag_24': data['lag_24'],
            'ev_sales': data['ev_sales'],
            'ev_sales_roll_mean': data['ev_sales_roll_mean'],
            'state_Delhi': 1 if data['state'].lower() == 'delhi' else 0
        }])
        
        xgb_pred = xgb_model.predict(features)[0]
        rf_pred = rf_model.predict(features)[0]
        
        return jsonify({
            'success': True,
            'predictions': {
                'xgboost': round(float(xgb_pred), 2),
                'random_forest': round(float(rf_pred), 2),
                'average': round(float((xgb_pred + rf_pred) / 2), 2)
            },
            'input': data
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
