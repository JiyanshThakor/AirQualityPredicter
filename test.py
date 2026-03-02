import pandas as pd
import joblib as jb

predictor = jb.load("Aqi-Predicter.pkl")

sample_input_dict = {
    'PM2.5 (ug/m3)': 92.0, 'PM10 (ug/m3)': 110.0, 'NO (ug/m3)': 18.5, 
    'NO2 (ug/m3)': 8.0, 'NOx (ppb)': 26.0, 'NH3 (ug/m3)': 22.4, 
    'SO2 (ug/m3)': 3.0, 'CO (mg/m3)': 0.48, 'Ozone (ug/m3)': 49.0,
    'Benzene (ug/m3)': 2.8, 'Toluene (ug/m3)': 6.2, 'Eth-Benzene (ug/m3)': 1.4,
    'MP-Xylene (ug/m3)': 3.5, 'O Xylene (ug/m3)': 1.8, 'Temp (degree C)': 25.0,
    'RH (%)': 51.0, 'WS (m/s)': 4.4, 'WD (deg)': 290.0, 'SR (W/mt2)': 620.0,
    'RF (mm)': 0.0, 'BP (mmHg)': 759.0, 'Xylene (ug/m3)': 5.3, 
    'AT (degree C)': 26.2, 'VWS (m/s)': 0.15, 'CH4 (ug/m3)': 1.3,
    'NOx (ug/m3)': 38.0, 'start_month_num': 3, 'start_year': 2026,
    'THC (ug/m3)': 1.9, 'BP (mg/m3)': 1012.0, 'NOx (ppm)': 0.026,
    'NMHC (ug/m3)': 0.6, 'Gust (km/hr)': 22.0, 'Variance (n)': 0.08,
    'Power (W)': 14.0, 'CO2 (mg/m3)': 418.0, 'Eth-Benzene ()': 1.4,
    'NH3 (ppb)': 28.0, 'BP (W/mt2)': 0.0
}

sample_df = pd.DataFrame([sample_input_dict])
prediction = predictor.predict(sample_df)

print("\n" + "="*30)
print(f"PREDICTED NEXT HOUR PM2.5: {prediction[0]:.2f}")
print("="*30)