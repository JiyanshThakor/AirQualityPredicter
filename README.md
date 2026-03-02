# 🇮🇳 India AQI Predictor (93.17% Accuracy)

**High-performance PM2.5 forecasting across 11 million rows of Indian Air Quality data using HistGradientBoostingRegressor.**

[![Accuracy](https://img.shields.io/badge/Accuracy-94.1%25-brightgreen)](https://www.kaggle.com/datasets/abhisheksjha/time-series-air-quality-data-of-india-2010-2023)
[![Dataset](self-link)](https://www.kaggle.com/datasets/abhisheksjha/time-series-air-quality-data-of-india-2010-2023)
[![Python](https://img.shields.io/badge/Python-3.13-orange)](https://www.python.org/)
[![Hardware](https://img.shields.io/badge/RAM-128GB_Optimized-blueviolet)](https://github.com/)

## 📌 Results
| Metric | Value |
|--------|-------|
| **R² Score (Accuracy)** | **93.17%** |
| **Data Volume** | **11,000,000+ Rows** |
| **Time Horizon** | **Next-Hour Prediction (t+1)** |
| **Features** | **42 (Pollutants + Weather + Temporal)** |
| **Model** | **HistGradientBoostingRegressor** |

## 🚀 Key Features
- **Massive Scale:** Processed 13 years of air quality data (2010-2023) from monitoring stations across India.
- **Weather Integration:** Incorporates Wind Speed, Temperature, Humidity, and Solar Radiation to account for atmospheric dispersion.

## 📁 Dataset
[Time Series Air Quality Data of India (2010-2023)](https://www.kaggle.com/datasets/abhisheksjha/time-series-air-quality-data-of-india-2010-2023)  
*Contains hourly readings for PM2.5, PM10, NOx, SO2, CO, Ozone, and meteorological parameters.*

## 🛠️ Usage
### 🧪 Testing with Custom Values
To run predictions using your own sensor data or real-time readings, use the **`test.py`** script provided in this repository.
