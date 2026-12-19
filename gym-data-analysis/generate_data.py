import numpy as np
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)


np.random.seed(42)

n = 1000

age = np.random.randint(18, 60, n)
gender = np.random.choice(
    ["Male", "Female"], n
)

weight = np.round(
    np.random.normal(70, 15, n), 1
)

height = np.round(
    np.random.normal(170, 10, n), 1
)

workout_type = np.random.choice(
    ["Cardio", "Strength", "Yoga", "HIIT"],
    n
)

membership_type = np.random.choice(
    ["Basic", "Standard", "Premium"],
    n,
    p=[0.4, 0.35, 0.25]
)

frequency = np.random.randint(1, 7, n)
duration = np.random.randint(20, 91, n)

calories = np.round(
    duration * np.random.uniform(4, 10, n)
).astype(int)

membership_months = np.random.randint(1, 37, n)

water = np.round(
    np.random.uniform(1, 5, n), 1
)

bmi = np.round(
    weight / ((height / 100) ** 2), 2
)

df = pd.DataFrame({
    "member_id": range(1001, 1001 + n),
    "age": age,
    "gender": gender,
    "membership_type": membership_type,
    "weight_kg": weight,
    "height_cm": height,
    "workout_type": workout_type,
    "workout_frequency": frequency,
    "workout_duration": duration,
    "calories_burned": calories,
    "membership_months": membership_months,
    "water_intake_liters": water,
    "bmi": bmi
})

# Add a few missing values for cleaning practice
df.loc[10:14, "weight_kg"] = np.nan
df.loc[20:24, "workout_duration"] = np.nan

# Save dataset
df.to_csv(DATA_DIR / "gym_members.csv", index=False)

print("Dataset created successfully!")
print(df.head())
print("Dataset shape:", df.shape)