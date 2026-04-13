import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# -----------------------------
# 1. LOAD DATA
# -----------------------------
df = pd.read_csv("data/energy.csv")

df['datetime'] = pd.to_datetime(df['datetime'])

# -----------------------------
# 2. FEATURE ENGINEERING
# -----------------------------
df['hour'] = df['datetime'].dt.hour
df['day'] = df['datetime'].dt.day
df['month'] = df['datetime'].dt.month

# -----------------------------
# 3. BASIC INSIGHTS
# -----------------------------
print("\n📊 DATA INSIGHTS")
print("Average Energy Consumption:", df['energy_consumption'].mean())
print("Max Usage:", df['energy_consumption'].max())
print("Min Usage:", df['energy_consumption'].min())

# -----------------------------
# 4. VISUALIZATION 1 - ENERGY TREND
# -----------------------------
plt.figure(figsize=(10,5))
plt.plot(df['datetime'], df['energy_consumption'], color='blue', marker='o')
plt.title("📈 Energy Consumption Over Time")
plt.xlabel("Time")
plt.ylabel("Energy Usage")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------
# 5. VISUALIZATION 2 - HOURLY PATTERN
# -----------------------------
hourly_avg = df.groupby('hour')['energy_consumption'].mean()

plt.figure(figsize=(8,5))
plt.bar(hourly_avg.index, hourly_avg.values, color='orange')
plt.title("⏰ Average Energy Usage by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Energy Consumption")
plt.grid(True)
plt.show()

# -----------------------------
# 6. MODEL TRAINING
# -----------------------------
X = df[['hour', 'day', 'month']]
y = df['energy_consumption']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

# -----------------------------
# 7. VISUALIZATION 3 - ACTUAL VS PREDICTED
# -----------------------------
plt.figure(figsize=(8,5))
plt.plot(y_test.values, label="Actual", color='green', marker='o')
plt.plot(y_pred, label="Predicted", color='red', marker='x')
plt.title("🎯 Actual vs Predicted Energy Consumption")
plt.legend()
plt.grid(True)
plt.show()

# -----------------------------
# 8. VISUALIZATION 4 - ERROR DISTRIBUTION
# -----------------------------
errors = y_test.values - y_pred

plt.figure(figsize=(8,5))
plt.hist(errors, bins=10, color='purple', edgecolor='black')
plt.title("📉 Prediction Error Distribution")
plt.xlabel("Error")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# -----------------------------
# 9. EVALUATION
# -----------------------------
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("\n📌 MODEL PERFORMANCE")
print("RMSE:", rmse)
print("R2 Score:", r2)