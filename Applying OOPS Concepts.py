class Weather:

    def __init__(self, city, temperature,
                 humidity, weather, timestamp):
        self.city = city
        self.temperature = temperature
        self.humidity = humidity

        self.weather = weather
        self.timestamp = timestamp

    def display(self):
        return f"{self.city} | {self.temperature}"