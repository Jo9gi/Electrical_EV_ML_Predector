document.getElementById('predictForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const btnText = document.getElementById('btnText');
    const loader = document.getElementById('loader');
    const resultSection = document.getElementById('resultSection');
    
    // Show loader
    btnText.style.display = 'none';
    loader.style.display = 'inline-block';
    
    const data = {
        hour: parseInt(document.getElementById('hour').value),
        day_of_week: parseInt(document.getElementById('day_of_week').value),
        month: parseInt(document.getElementById('month').value),
        is_holiday: 0,
        lag_1: parseFloat(document.getElementById('lag_1').value),
        lag_24: parseFloat(document.getElementById('lag_24').value),
        ev_sales: parseInt(document.getElementById('ev_sales').value),
        ev_sales_roll_mean: parseFloat(document.getElementById('ev_sales_roll_mean').value),
        state: document.getElementById('state').value
    };
    
    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            document.getElementById('xgb_pred').textContent = result.predictions.xgboost;
            document.getElementById('rf_pred').textContent = result.predictions.random_forest;
            document.getElementById('avg_pred').textContent = result.predictions.average;
            
            resultSection.style.display = 'block';
            resultSection.scrollIntoView({ behavior: 'smooth' });
        } else {
            alert('Error: ' + result.error);
        }
    } catch (error) {
        alert('Error connecting to server: ' + error.message);
    } finally {
        btnText.style.display = 'inline';
        loader.style.display = 'none';
    }
});
