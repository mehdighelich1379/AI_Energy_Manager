# ⚡ AI Energy Manager  

## 📖 Story & Motivation  
In advanced countries, Artificial Intelligence is already being used to predict electricity demand and manage power grids more efficiently. This prevents blackouts, optimizes the use of resources, and reduces costs.  

### 📉 The Reality of Power Outages in Iran

The importance of this project becomes clearer when looking at real statistics of electricity blackouts in Iran:

- In **summer 2024 (1403)**, the country faced an **electricity shortage of about 14,000 MW** — equivalent to twice the total electricity production of a neighboring country like Azerbaijan.  

- In **winter 2024**, a natural gas shortage forced the government to shut down **schools, offices, shopping centers, and even highways in 23 provinces**.  

- In **summer 2025 (1404)**, people experienced **daily blackouts lasting up to 4 hours without prior notice**, despite the government’s official policy of capping outages at 2 hours.  

- **Inequality in blackouts:** In Tehran, **northern districts** experienced only about **1% of outages**, while **southern districts** endured more than **30%**.  

- To reduce stress on the grid, the government **repeatedly closed banks and public offices nationwide**, for example in **August 2026 (Mordad 1405)**.  

➡️ These figures show that **smart energy management and electricity demand forecasting are urgent and vital needs for Iran**.  


In Iran, we often face blackouts during hot summers or cold winters, when electricity demand reaches its peak. The question we asked was:  

👉 *Can we also use AI to anticipate these peaks and manage our energy better?*  

This project is a step toward answering that. By combining electricity consumption data with weather conditions, we trained AI models to forecast electricity demand 1 hour, 6 hours, and 24 hours ahead. These forecasts can help grid operators prepare in advance, avoid blackouts, and optimize resource allocation.  

---

Due to limited access to Iranian data, this project was carried out using Spanish data. However, the core idea is the same, and with access to Iranian data, the same approach could be applied.

---

## 🌍 Leading Countries Using AI in Energy Management  

- 🇺🇸 **United States** → Utilities like Duke Energy and NextEra use AI for demand forecasting, renewable energy integration, and predictive maintenance across large-scale power grids.  

- 🇪🇸 **Spain (Iberdrola)** → Runs AI platforms that forecast wind and solar generation in real time, directly supporting grid balancing and blackout prevention.  

- 🇨🇳 **China (State Grid Corporation)** → The world’s largest power company, deploying AI at national scale for demand prediction, fault detection, and renewable energy management.

---

## 🎯 Objectives  
- Predict short-term and day-ahead electricity demand.  
- Identify peak load times to help prevent widespread blackouts.  
- Explore the impact of weather and renewable sources on energy demand.  
- Demonstrate how AI can support better energy management in Iran.  

---

## ⚙️ Methodology  
1. **Data Collection**  
   - Electricity load & price data.
   - Weather features: temperature, humidity, wind, solar, etc.  

2. **Feature Engineering**  
   - Lag features (previous load values).  
   - Rolling averages for short/long-term trends.  
   - Time-based features (hour, weekday, month).  

3. **Models**  
   - LSTM (Long Short-Term Memory).  
   - GRU (Gated Recurrent Unit).  
   - Baseline Naive model (persistence).  

4. **Forecast Horizons**  
   - **1h ahead** (short-term).  
   - **6h ahead** (intra-day).  
   - **24h ahead (t+24)** (day-ahead, single-step).  
   - **24h multi-step** (predicting a full daily profile).  

---

## 📂 Project Structure  

```bash
AI_Energy_Manager/
│
├── data/                     
│   ├── concat/
│   │   └── Electricite_and_Weather_Madrid.csv
│   ├── elec/
│   │   └── electricite.csv
│   └── Weather/
│       └── weather.csv
│
├── model/                    
│   ├── best_lstm_1h.keras
│   ├── best_lstm_6h.keras
│   ├── best_multistep24.keras
│   └── best_tplus24.keras
│
├── notebook/                 
│   ├── EDA/
│   │   ├── 01_EDA_weather.ipynb
│   │   ├── 02_EDA_energy.ipynb
│   │   └── 03_EDA_concat.ipynb
│   │
│   ├── LSTM_6h/
│   │   └── lstm_6h.ipynb
│   │
│   ├── LSTM_hourly/
│   │   └── lstm_hourly.ipynb
│   │
│   ├── PeakForecast_24h/
│   │   └── lstm_24h.ipynb
│   │
│   └── 04_Model_Building.ipynb
│
├── reports/                  
│   ├── average_generation.png
│   ├── average_share_of_generation_sources.png
│   ├── correlation_heatmap_of_all_features.png
│   ├── Electricity_Load_Forecasting_1_Hour_Ahead.png
│   ├── Electricity_Load_Forecasting_6_Hour_Ahead.png
│   ├── Electricity_Load_Forecasting_24.png
│   ├── Electricity_Load_Forecasting_24h_Profile.png
│   ├── hourly_electricity_price_distribution.png
│   ├── monthly_solar_distribution.png
│   ├── monthly_temp_distribution.png
│   ├── Peak_calculation_and_display.png
│   ├── weather_condition_frequency.png
│   ├── weekday_electricity_price_distribution.png
│   └── weekday_price_distribution.png
│
├── utils/
│   └── preprocessing.py
│
├── LICENSE
└── README.md

```

---

## 📊 Results  

### 🔹 1-Hour Ahead Forecast  
- LSTM → MAE: **460.9**, RMSE: **684.5**, R²: **0.9771**, MAPE: **1.62%**  
- Naive → MAE: 1985.1, RMSE: 2586.8, R²: 0.6722, MAPE: 7.05%  

✅ LSTM reduces error by more than 75% compared to naive.  

---

### 🔹 6-Hour Ahead Forecast  
- LSTM → MAE: **1071.7**, RMSE: **1567.1**, R²: **0.8797**, MAPE: **3.76%**  
- Naive → MAE: 4947.0, RMSE: 6124.1, R²: -0.8374, MAPE: 17.79%  

✅ Model is highly effective in capturing medium-term dynamics.  

---

### 🔹 24-Hour Ahead (t+24, next-day same hour)  
- MAE: **1652.3**, RMSE: **2374.7**, R²: **0.7240**  

---

### 🔹 24-Hour Multi-step Forecast (Profile)  
- MAE@24h: **1674.6**, RMSE@24h: **2407.4**, R²@24h: **0.7159**  
- Peak Forecast: **35,357 MW at hour 20**  
- Actual Peak: **35,725 MW at hour 20**  
- Peak Error: **-368 MW (-1.03%)**  

✅ Peak load forecasting is highly accurate, error ~1%.  

---

## 🖼️ Reports & Visualizations  

### Average Share of Generation Sources  
![average_share_of_generation_sources](reports/average_share_of_generation_sources.png)  

#### 🔹 Insights  

- **Nuclear power** has the largest share (~24%).  
- Followed by **fossil gas** (~22%) and **onshore wind** (~21%).  
- **Solar** is still relatively small (~6%) but is **steadily increasing**.  
- **Hard coal** still contributes (~17%), though its **phase-out** looks inevitable in the future.  

---

### Correlation Heatmap of Features  
![correlation_heatmap_of_all_features](reports/correlation_heatmap_of_all_features.png)  

#### 🔹 Insights  

1) **Load vs Forecast**  
- The actual load is highly correlated (~0.99) with the forecasted load.  
- This indicates very accurate load forecasting models.  

---

2) **Price vs Load**  
- Electricity price shows a moderate positive correlation (~0.4–0.5) with load.  
- Higher demand often leads to higher prices, but other factors also play a role.  

---

3) **Price vs Generation Sources**  
- Fossil generation (especially gas and coal) has a positive correlation with price.  
- Renewables (wind, solar) show weaker or even negative correlation with price.  

---

4) **Weather vs Load**  
- Temperature and load follow a U-shaped relationship: both cold and hot weather increase demand.  
- The linear correlation is weak, but non-linear effects are significant.  

---

5) **Wind vs Wind Power**  
- Wind speed is strongly correlated (~0.6) with wind generation.  
- This shows wind directly drives wind energy output.  

---

6) **Cloud Cover vs Solar**  
- Cloud cover has a clear negative correlation with solar generation.  
- More clouds reduce solar power output.  

---

7) **Rainfall vs Hydro**  
- Rainfall has a weak positive correlation with hydro generation.  
- Its impact is more visible on longer time scales (e.g., monthly).  


### Electricity Price Distribution by Day of Week  
![weekday_electricity_price_distribution](reports/weekday_electricity_price_distribution.png)  

#### 🔹 Insights 

- Prices are **higher and more volatile on weekdays (Mon–Fri)** with medians around **60 €/MWh**.  
- On **Saturdays and Sundays**, prices are noticeably lower (median ~**50 €/MWh**).  
- More **outliers** appear on weekdays, especially on **Mondays and Wednesdays** → reflecting sudden demand surges or market stress.  
- This highlights that **economic and industrial activity** drives electricity price fluctuations during the week.  


---


### Forecasting Models & Results  

#### 1-Hour Ahead Forecast (LSTM)  
![Electricity_Load_Forecasting_1_Hour_Ahead](reports/Electricity_Load_Forecasting_1_Hour_Ahead.png)  
This model can predict electricity demand for the **next hour**.  
For example, if it’s 3:00 PM now, it tells you the expected load at 4:00 PM.  

This kind of forecasting is crucial for **real-time grid control**,  
helping operators react quickly when demand goes up or down.  

**Model Results (1h ahead):**  
MAE: ~461 MW  
RMSE: ~684 MW  
R²: ~0.98  
MAPE: ~1.6%  

---

#### 6-Hour Ahead Forecast (LSTM)  
![Electricity_Load_Forecasting_6_Hour_Ahead](reports/Electricity_Load_Forecasting_6_Hour_Ahead.png)  

This model can predict electricity demand for the **next 6 hours**.  
So if it’s 2:00 PM now, it tells you what the load will be around 8:00 PM.  

It’s really useful for **day-to-day grid operations**,  
especially when planning for **peak hours** in the evening.  

**Model Results (6h ahead):**  
MAE: ~1072 MW  
RMSE: ~1567 MW  
R²: ~0.88  
MAPE: ~3.7%  

---

#### 24-Hour Ahead Forecast (t+24)  
![Electricity_Load_Forecasting_24](reports/Electricity_Load_Forecasting_24.png)  

This model can forecast electricity demand **one full day ahead (24 hours later)**.  
Unlike the 24h profile model (which predicts each hour of tomorrow),  
this one predicts just **a single value — the load at the same hour tomorrow (t+24)**.  

It’s very useful for tasks like **power plant capacity planning**  
or **day-ahead electricity market bidding**.  

**Model Results (24h ahead):**  
MAE: ~1652 MW  
RMSE: ~2375 MW  
R²: ~0.72  
MAPE: ~5.7%  

---

#### 24-Hour Multi-step Forecast (Profile)  
![Electricity_Load_Forecasting_24h_Profile](reports/Electricity_Load_Forecasting_24h_Profile.png)  

This model predicts the **entire next day’s load profile** hour by hour.  
Unlike the t+24 point model (which outputs only one value), this provides a **full curve** of tomorrow’s demand.  

This is very helpful for grid operators because it shows in advance:  
**When tomorrow’s peak demand will happen**  
**When the lowest demand will occur**  
How to optimally schedule **power plants and storage systems**.  

**Model Results (24h profile):**  
MAE@24h : ~1675 MW  
RMSE@24h: ~2407 MW  
R²@24h  : ~0.72  

---

#### Peak Load Calculation  
![Peak_calculation_and_display](reports/Peak_calculation_and_display.png)  

This chart shows that besides hourly forecasts,  
the model can also **predict tomorrow’s peak hour and value**.  

In this example:  
The actual peak happened at **hour 20**, with **35725 MW**.  
The model predicted the peak at the **same hour**, with **35357 MW**.  
The error was only **368 MW (-1.03%)**, which is very small and acceptable.  

---

---

## 📬 Contact  

If you are interested in this project or would like to collaborate, feel free to connect with me:  

🔗 [LinkedIn](https://www.linkedin.com/in/mehdighelich)  
