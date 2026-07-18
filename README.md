# 🏠 AI House Price Prediction System

An end-to-end Machine Learning web application that predicts house prices based on property features using a **Random Forest Regression** model. The project provides real-time predictions through a **FastAPI** backend and an interactive **Streamlit** frontend.

---

## 📌 Features

- 🤖 House Price Prediction using Machine Learning
- 🌲 Random Forest Regression Model
- ⚙️ FastAPI REST API for real-time predictions
- 🎨 Interactive Streamlit Web Interface
- 💰 Prediction Range (Minimum & Maximum Price)
- 🏡 House Category Classification (Budget, Medium, Premium, Luxury)
- 🏦 Loan & EMI Calculator
- 🇮🇳 Indian Currency Formatting
- ❌ Error Handling for API Connectivity

---

## 🛠️ Tech Stack

**Languages**
- Python

**Libraries & Frameworks**
- Scikit-learn
- Pandas
- NumPy
- FastAPI
- Streamlit
- Joblib

**Machine Learning**
- Random Forest Regression
- Data Preprocessing
- Feature Engineering
- Model Training & Prediction

---

## 📂 Project Structure

```
AI-House-Price-Prediction/
│
├── backend/
│   ├── main.py
│   ├── house_model.pkl
│   └── requirements.txt
│
├── frontend/
│   └── app.py
│
├── dataset/
│   └── house_data.csv
│
├── README.md
└── requirements.txt
```

---

## 🔄 Project Workflow

```
Housing Dataset (CSV)
        │
        ▼
 Data Preprocessing
        │
        ▼
 Feature Engineering
        │
        ▼
 Random Forest Training
        │
        ▼
 Save Trained Model (.pkl)
        │
        ▼
 FastAPI Backend
        │
        ▼
 Streamlit Frontend
        │
        ▼
 House Price Prediction
```

---

## 🚀 Getting Started

### Clone the Repository

```bash
git clone https://github.com/gitamit29/AI-House-Price-Prediction.git
cd AI-House-Price-Prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run FastAPI Backend

```bash
uvicorn main:app --reload
```

Backend URL:

```
http://127.0.0.1:8000
```

API Documentation:

```
http://127.0.0.1:8000/docs
```

### Run Streamlit Frontend

```bash
streamlit run app.py
```

---

## 📊 Input Features

- Area (Sq.ft)
- Annual Income
- Bedrooms
- Bathrooms
- Floors
- House Age
- Location Score
- Parking Spaces

---

## 📈 Output

- Predicted House Price
- Minimum Price Estimate
- Maximum Price Estimate
- Property Category
- Loan Amount
- Monthly EMI
- Total Loan Repayment

---

## 💡 Future Enhancements

- Interactive Analytics Dashboard
- SHAP Explainable AI
- Model Comparison (Random Forest vs XGBoost)
- Docker Support
- Cloud Deployment (AWS/Render)
- PDF Report Generation

---

## 👨‍💻 Author

**Amit Shinde**

- LinkedIn: [*(Add your LinkedIn profile)*](https://www.linkedin.com/in/amit-shinde-306601291/)
- GitHub: https://github.com/gitamit29
