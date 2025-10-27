from fastapi import FastAPI,Query
from fastapi.responses import JSONResponse
import pandas as pd

from schemas.user_input import HouseInput
from typing import Optional


from model.predict import predict_price, forecast_price



app = FastAPI(
    title="🏠 House Price Prediction API",
    description="Predict house prices using ML with structural + location-based features",
    version="1.0"
)


@app.get("/")

def home():
    return JSONResponse(status_code=200,content={
        "message": "🏠 Welcome to the House Price Prediction API! Use the /predict"})


# ✅ Route: /predict
@app.post("/predict")
def predict_house_price(data: HouseInput, years_ahead: Optional[int] = Query(0, ge=0, le=20, description="Number of years ahead to forecast price")):
    try:
        # Build input DataFrame
        input_df = {
            "number of bedrooms": data.bedrooms,
            "number of bathrooms": data.bathrooms,
            "living area": data.living_area,
            "lot area": data.lot_area,
            "Built Year": data.built_year,
            "living_area_renov": data.living_area_renov,
            "lot_area_renov": data.lot_area_renov,
            "Number of schools nearby": data.schools_nearby,
            "Distance from the airport": data.distance_airport,
            "Postal Code": data.postal_code,
            "house_age": data.house_age,
            "city_tier": data.city_tier,
            "income_group": data.income_group
        }

        # Predict today's price
        current_price = predict_price(input_df)

        # Forecast future price if years_ahead > 0
        future_price = forecast_price(current_price, years_ahead) if years_ahead else None

        # Return response
        response = {
            "predicted_price_in_inr": round(current_price, 2),

            
            "message": "✅ Prediction successful"
        }

        if years_ahead:
            response["forecast_years_ahead"] = years_ahead
            response["forecasted_price_in_inr"] = future_price

        return JSONResponse(status_code=200, content=response)

    except Exception as e:
        return JSONResponse(status_code=500, content={
            "error": str(e),
            "message": "❌ Internal server error during prediction"
        })