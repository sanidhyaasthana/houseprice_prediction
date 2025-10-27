import streamlit as st
import pandas as pd
import datetime
import requests

# ========== Streamlit Page Config ==========
st.set_page_config(page_title="🏠 House Price Predictor + Forecast", page_icon="📈")

st.title("🏠 Indian House Price Predictor")
st.markdown("**Get today's house price + forecast future value**")

city = st.sidebar.selectbox("Select City", [
    "Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune",
    "Lucknow", "Indore", "Jaipur", "Coimbatore", "Patna", "Other"
])

postal_code = st.sidebar.text_input("Postal Code", value="226001")
income_group = st.sidebar.radio("Income Group", ["low", "mid", "high"])

# ========== Property Inputs ==========
st.header("🏗️ Property Details")

bedrooms = st.slider("Number of Bedrooms", 1, 10, 3)
bathrooms = st.slider("Number of Bathrooms", 1, 10, 2)
living_area = st.number_input("Living Area (in sq ft)", min_value=100.0, value=1200.0)
lot_area = st.number_input("Lot Area (in sq ft)", min_value=200.0, value=1800.0)
built_year = st.slider("Year Built", 1950, datetime.datetime.now().year, 2015)
schools_nearby = st.slider("Schools Nearby (within 2 km)", 0, 20, 5)
distance_airport = st.number_input("Distance to Airport (in km)", min_value=0.1, value=8.5)

# ========== Forecast ==========
st.subheader("📈 Future Forecast")
years_ahead = st.slider("Years Ahead to Forecast Price", min_value=0, max_value=20, value=0, help="Set 0 to skip forecasting")

# ========== Compute Derived Inputs ==========
tier_1 = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
tier_2 = ["Jaipur", "Lucknow", "Indore", "Patna", "Surat", "Nagpur", "Coimbatore", "Bhopal", "Vadodara", "Visakhapatnam", "Chandigarh", "Rajkot", "Ludhiana", "Agra", "Nashik"]

if city in tier_1:
    city_tier = 1
elif city in tier_2:
    city_tier = 2
else:
    city_tier = 3

house_age = 2025 - built_year
living_area_renov = living_area * 0.98
lot_area_renov = lot_area * 0.95

# ========== Submit Button ==========
if st.button("🔮 Predict"):

    input_payload = {
        "city": city,
        "income_group": income_group,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "living_area": living_area,
        "lot_area": lot_area,
        "built_year": built_year,
        "schools_nearby": schools_nearby,
        "distance_airport": distance_airport,
        "postal_code": postal_code,
        "city_tier": city_tier
    }

    try:


        url = f"http://localhost:8000/predict?years_ahead={years_ahead}"
        response = requests.post(url, json=input_payload)

        if response.status_code == 200:
            result = response.json()
            st.success(f"💰 **Estimated Current Price: ₹{result['predicted_price_in_inr']:,}**")
            if "forecasted_price_in_inr" in result:
                st.info(f"📅 Price after {result['forecast_years_ahead']} years: ₹{result['forecasted_price_in_inr']:,}")
        else:
            st.error(f"❌ Error: {response.status_code} | {response.text}")

    except Exception as e:
        st.error(f"⚠️ Could not connect to API: {str(e)}")

# ========== Footer ==========
st.markdown("---\nBuilt by 🚀 Sanidhya — Forecast powered by ML + 📈 Growth Rate")
