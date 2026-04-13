import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor

# Load dataset
df = pd.read_csv("data/energy.csv")
df['datetime'] = pd.to_datetime(df['datetime'])

# Feature engineering
df['hour'] = df['datetime'].dt.hour
df['day'] = df['datetime'].dt.day
df['month'] = df['datetime'].dt.month

X = df[['hour', 'day', 'month']]
y = df['energy_consumption']

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# -----------------------------
# FUTURE PREDICTION (NEXT 24 HOURS)
# -----------------------------
future_dates = pd.date_range(start=df['datetime'].max(), periods=25, freq='H')[1:]

future_data = pd.DataFrame({
    "datetime": future_dates,
    "hour": future_dates.hour,
    "day": future_dates.day,
    "month": future_dates.month
})

future_data['prediction'] = model.predict(future_data[['hour','day','month']])

print("\n🔮 NEXT 24 HOURS FORECAST:")
print(future_data[['datetime','prediction']])

# Save results
future_data.to_csv("outputs/predictions.csv", index=False)
print("\n✅ Predictions saved!")