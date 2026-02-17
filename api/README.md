# Energy Demand Prediction API

A Flask REST API for predicting energy demand for electric vehicles using trained ML models.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the API
```bash
python app.py
```

The API will start at `http://127.0.0.1:5000`

### 3. Test the API
```bash
python test_api.py
```

## API Endpoints

### GET `/`
Returns API information and available endpoints.

### GET `/health`
Health check endpoint.

### POST `/predict`
Make energy demand predictions.

**Request Body:**
```json
{
    "hour": 14,
    "day_of_week": 2,
    "month": 5,
    "is_holiday": 0,
    "lag_1": 120.5,
    "lag_24": 110.3,
    "ev_sales": 15,
    "ev_sales_roll_mean": 12.7,
    "state": "Delhi"
}
```

**Parameters:**
- `hour`: Hour of day (0-23)
- `day_of_week`: Day of week (0=Monday, 6=Sunday)
- `month`: Month (1-12)
- `is_holiday`: Holiday flag (0 or 1)
- `lag_1`: Energy demand 1 hour ago (MWh)
- `lag_24`: Energy demand 24 hours ago (MWh)
- `ev_sales`: EV sales quantity
- `ev_sales_roll_mean`: 7-day rolling mean of EV sales
- `state`: "Delhi" or "Andhra Pradesh"

**Response:**
```json
{
    "success": true,
    "predictions": {
        "xgboost": 114.22,
        "random_forest": 115.30,
        "average": 114.76
    },
    "input": {...}
}
```

## Using cURL

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "hour": 14,
    "day_of_week": 2,
    "month": 5,
    "is_holiday": 0,
    "lag_1": 120.5,
    "lag_24": 110.3,
    "ev_sales": 15,
    "ev_sales_roll_mean": 12.7,
    "state": "Delhi"
  }'
```

## Model Performance

- **XGBoost**: RMSE: 4.48, Accuracy: 97.88%
- **Random Forest**: RMSE: 4.97, Accuracy: 97.58%
