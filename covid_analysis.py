import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
# Uses the file present in this folder: covid_data.csv
df = pd.read_csv("covid_data.csv")

# Basic validation (clear errors instead of confusing stack traces)
required_cols = {"Date", "Confirmed", "Deaths", "Recovered"}
missing = required_cols - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns in covid_data.csv: {sorted(missing)}")

# Display first rows
print("First rows:\n", df.head(), "\n")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
if df["Date"].isna().any():
    bad = df[df["Date"].isna()].head(5)
    raise ValueError(f"Some rows have invalid Date values. Example rows:\n{bad}")

# Group data by date
# (If each date already appears once, this will just preserve values.)
daily_data = df.groupby("Date")[["Confirmed", "Deaths", "Recovered"]].sum().sort_index()

# Summary
print("Daily summary (numeric stats):\n", daily_data.describe(), "\n")

# Style
sns.set_style("darkgrid")

# Confirmed Cases
plt.figure(figsize=(10, 5))
plt.plot(daily_data.index, daily_data["Confirmed"], marker="o", linewidth=1.5)
plt.title("Daily Confirmed Cases")
plt.xlabel("Date")
plt.ylabel("Cases")
plt.tight_layout()
plt.show()

# Deaths
plt.figure(figsize=(10, 5))
plt.plot(daily_data.index, daily_data["Deaths"], marker="o", color="crimson", linewidth=1.5)
plt.title("Deaths Trend")
plt.xlabel("Date")
plt.ylabel("Deaths")
plt.tight_layout()
plt.show()

# Recovered
plt.figure(figsize=(10, 5))
plt.plot(daily_data.index, daily_data["Recovered"], marker="o", color="green", linewidth=1.5)
plt.title("Recovery Trend")
plt.xlabel("Date")
plt.ylabel("Recovered")
plt.tight_layout()
plt.show()

