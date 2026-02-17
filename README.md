# Energy Demand Forecasting for Electric Vehicles

Machine Learning project to forecast energy demand for electric vehicles using Random Forest and XGBoost models.

## 📁 Project Structure

```
code_Forecasting_Energy_Demand_EV/
├── api/                    # Flask API
│   ├── app.py             # Main API application
│   └── README.md          # API documentation
├── models/                 # Trained ML models
│   ├── rf_model.pkl       # Random Forest model
│   ├── xgb_model.pkl      # XGBoost model
│   ├── scaler_X.pkl       # Feature scaler
│   └── scaler_y.pkl       # Target scaler
├── data/                   # Datasets
│   ├── dataset_tk.csv     # Energy demand data
│   ├── EV_Dataset.csv     # EV sales data
│   ├── test_data.csv      # Test dataset
│   └── forecast_results.csv # Prediction results
├── notebooks/              # Jupyter notebooks
│   └── Forecasting_Energy_Demand_EV.ipynb
├── tests/                  # Test scripts
│   └── test_api.py        # API testing script
├── requirements.txt        # Dependencies
└── README.md              # This file
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the API
```bash
cd api
python app.py
```

### 3. Test the API
```bash
cd tests
python test_api.py
```

## 📊 Model Performance

- **XGBoost**: RMSE: 4.48, Accuracy: 97.88%
- **Random Forest**: RMSE: 4.97, Accuracy: 97.58%

## 🔧 Usage

### API Prediction
```python
import requests

data = {
    'hour': 14,
    'day_of_week': 2,
    'month': 5,
    'is_holiday': 0,
    'lag_1': 120.5,
    'lag_24': 110.3,
    'ev_sales': 15,
    'ev_sales_roll_mean': 12.7,
    'state': 'Delhi'
}

response = requests.post('http://127.0.0.1:5000/predict', json=data)
print(response.json())
```

## 📝 Features

- Energy demand forecasting using ML models
- REST API for predictions
- Support for Delhi and Andhra Pradesh states
- Temporal and lag features
- Model persistence and loading

## 🛠️ Technologies

- Python 3.11+
- Flask (API)
- scikit-learn (Random Forest)
- XGBoost
- pandas, numpy
- matplotlib, seaborn
