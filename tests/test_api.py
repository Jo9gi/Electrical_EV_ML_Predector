import requests
import json

# API endpoint
url = 'http://127.0.0.1:5000/predict'

# Example 1: Delhi prediction
delhi_data = {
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

# Example 2: Andhra Pradesh prediction
ap_data = {
    'hour': 10,
    'day_of_week': 1,
    'month': 12,
    'is_holiday': 0,
    'lag_1': 196.5,
    'lag_24': 150.3,
    'ev_sales': 299,
    'ev_sales_roll_mean': 9.66,
    'state': 'Andhra Pradesh'
}

print("Testing Energy Demand Prediction API\n")
print("="*50)

# Test Delhi
print("\n1. Delhi Prediction:")
response = requests.post(url, json=delhi_data)
print(json.dumps(response.json(), indent=2))

# Test Andhra Pradesh
print("\n2. Andhra Pradesh Prediction:")
response = requests.post(url, json=ap_data)
print(json.dumps(response.json(), indent=2))

# Test health endpoint
print("\n3. Health Check:")
health_response = requests.get('http://127.0.0.1:5000/health')
print(json.dumps(health_response.json(), indent=2))
