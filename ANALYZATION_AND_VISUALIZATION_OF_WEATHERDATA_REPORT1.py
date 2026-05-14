from tabulate import tabulate

data = [
    ["Chennai", 31.45, 70, "clear sky", "2026-05-06 10:00:01"],
    ["Mumbai", 29.80, 75, "few clouds", "2026-05-06 10:00:02"],
    ["Delhi", 33.20, 60, "haze", "2026-05-06 10:00:03"]
]

columns = ["city", "temperature", "humidity", "weather", "timestamp"]

print(tabulate(data, headers=columns, tablefmt="grid"))



import pandas as pd

# Create data
data = {
    "temperature": [31.45, 29.80, 33.20],
    "humidity": [70, 75, 60]
}

# Create DataFrame
df = pd.DataFrame(data)

# Generate summary statistics
summary = df.describe()

# Print output
print(summary)
print(df[["temperature"]].describe())
