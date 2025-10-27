🏠 House Price Prediction (FastAPI + Streamlit)

A machine learning web app that predicts house prices using a trained Scikit-learn model.  
FastAPI serves as the backend API, and Streamlit provides an interactive frontend UI.

---

🚀 Features
- Streamlit UI for easy user interaction  
- FastAPI backend for fast predictions  
- Pre-trained Scikit-learn model (`house_price_model.pkl`)  
- Real-time prediction results  

---

📦 Installation

git clone https://github.com/sanidhyaasthana/houseprice_prediction.git
cd houseprice_prediction
pip install -r requirements.txt
▶️ Run the Application
Step 1: Start FastAPI Server
bash
Copy code
uvicorn app:app --reload
Server will start at:
👉 http://127.0.0.1:8000

Step 2: Run Streamlit Frontend
Open a new terminal and run:

bash
Copy code
streamlit run frontend.py
(Replace frontend.py with your actual Streamlit file name if different.)

App will open in your browser at:
👉 http://localhost:8501

⚙️ Tech Stack
Python

FastAPI

Streamlit

Scikit-learn

Joblib

Pandas

