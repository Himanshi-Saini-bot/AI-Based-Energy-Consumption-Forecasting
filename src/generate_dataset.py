import pandas as pd
import numpy as np

# -----------------------------
# GENERATE 30 DAYS DATA
# -----------------------------
date_range = pd.date_range(start="2024-01-01", end="2024-01-30 23:00:00", freq="H")

data = []

for dt in date_range:
    hour = dt.hour

    # realistic energy pattern
    if 0 <= hour < 5:
        base = 110
    elif 5 <= hour < 10:
        base = 180
    elif 10 <= hour < 17:
        base = 220
    elif 17 <= hour < 21:
        base = 320   # peak hours
    else:
        base = 150

    # add randomness (real-world noise)
    noise = np.random.randint(-15, 15)

    consumption = base + noise

    data.append([dt, consumption])

# create dataframe
df = pd.DataFrame(data, columns=["datetime", "energy_consumption"])

# save file
df.to_csv("data/energy.csv", index=False)

print("✅ Dataset generated successfully!")
print(df.head())