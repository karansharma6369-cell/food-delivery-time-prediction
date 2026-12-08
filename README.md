# 🍔 Food Delivery Time Prediction

A Machine Learning-powered web application that estimates food delivery time based on real-world delivery conditions such as distance, weather, traffic, vehicle type, preparation time, and courier experience.

## 🚀 Live Demo

**[Try FoodTime – Food Delivery Predictor](https://food-delivery-time-prediction-mtgt.onrender.com/)**

## 📌 Project Overview

FoodTime predicts the estimated delivery time (in minutes) using a trained Machine Learning regression model.

Users can enter delivery-related information through a simple web interface and receive an estimated delivery time instantly.

The project combines Machine Learning with FastAPI to make model predictions accessible through a web application.

## ✨ Features

- Predicts estimated food delivery time.
- Interactive and user-friendly web interface.
- Takes multiple delivery conditions as input.
- FastAPI-powered prediction endpoint.
- Integrated frontend and backend in one application.
- Deployed on Render.

## 🧠 Input Features

The prediction model uses the following inputs:

| Feature | Description |
|---|---|
| Distance (km) | Delivery distance |
| Weather | Current weather conditions |
| Traffic Level | Traffic conditions |
| Time of Day | Time period of delivery |
| Vehicle Type | Delivery vehicle |
| Preparation Time (min) | Food preparation time |
| Courier Experience (years) | Delivery partner's experience |

## 🛠️ Tech Stack

**Machine Learning & Data Processing**
- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib

**Backend**
- FastAPI
- Uvicorn
- Pydantic

**Frontend**
- HTML
- CSS
- JavaScript

**Deployment**
- Render

## 📂 Project Structure

```text
Food Delivery app/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   └── delivery_model.pkl
│
├── frontend/
│   └── index.html
│
├── public/
│   └── static/
│       ├── style.css
│       └── script.js
│
├── requirements.txt
├── .python-version
└── .gitignore
```

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the project directory

```bash
cd "Food Delivery app"
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the application

```bash
uvicorn backend.main:app --reload
```

### 7. Open in browser

```text
http://127.0.0.1:8000/
```

## 🔌 API Documentation

The application provides a prediction endpoint built using FastAPI.

**POST** `/predict`

Example request:

```json
{
  "Distance_km": 5.5,
  "Weather": "Clear",
  "Traffic_Level": "Medium",
  "Time_of_Day": "Afternoon",
  "Vehicle_Type": "Bike",
  "Preparation_Time_min": 15,
  "Courier_Experience_yrs": 2
}
```

Example response:

```json
{
  "predicted_delivery_time": 32.45,
  "unit": "minutes"
}
```

*Note: The example values are illustrative. Use values supported by the model's training data.*

Interactive API documentation:

**[Open API Docs](https://food-delivery-time-prediction-mtgt.onrender.com/docs)**

## ☁️ Deployment

The application is deployed on **Render** as a single web service, integrating the frontend, FastAPI backend, and trained Machine Learning model.

## 🎯 Project Goal

The goal of this project is to apply Machine Learning to a practical food delivery problem and understand how a trained model can be integrated into a full-stack web application.

---

**Built with Python, Machine Learning & FastAPI.**
