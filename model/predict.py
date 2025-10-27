import joblib
import pandas as pd

# Load model once on module import
model = joblib.load("model/house_price_model.pkl")

def predict_price(data: dict):
    input_df = pd.DataFrame([data])
    
    return model.predict(input_df)[0]
    


def forecast_price(current_price: float, years_ahead: int, annual_growth: float = 0.088):
    return round(current_price * ((1 + annual_growth) ** years_ahead), 2)


