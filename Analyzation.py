import pandas as pd

# Create data (exact values you want)
data = [
    {
        "city": "Chennai",
        "temperature": 31.45,
        "humidity": 70,
        "weather": "clear sky",
        "timestamp": "2026-05-06 10:00:01"
    },
    {
        "city": "Mumbai",
        "temperature": 29.80,
        "humidity": 75,
        "weather": "few clouds",
        "timestamp": "2026-05-06 10:00:02"
    },
    {
        "city": "Delhi",
        "temperature": 33.20,
        "humidity": 60,
        "weather": "haze",
        "timestamp": "2026-05-06 10:00:03"
    }
]

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv("weather_data.csv", index=False)

# Print output
print(df)


