import pandas as pd

class TransformWeather:

    def clean_data(self, data):

        df = pd.DataFrame([data])

        # Kelvin → Celsius
        df["temperature"] = df["temperature"] - 273.15

        # Round values
        df["temperature"] = df["temperature"].round(2)

        # Remove duplicates
        df.drop_duplicates(inplace=True)

        # Handle NULLs
        df.fillna("Unknown", inplace=True)

        return df