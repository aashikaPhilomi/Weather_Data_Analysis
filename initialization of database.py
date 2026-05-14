import mysql.connector

class DatabaseManager:

    def __init__(self):

        self.conn = mysql.connector.connect(
            host="mysql",
            user="root",
            password="root",
            database="weather_db"
        )

        self.cursor = self.conn.cursor()

    def create_table(self):

        query = """
        CREATE TABLE IF NOT EXISTS weather_table(
            id INT AUTO_INCREMENT PRIMARY KEY,
            city VARCHAR(50),
            temperature FLOAT,
            humidity INT,
            weather VARCHAR(100)
        )
        """

        self.cursor.execute(query)

    def insert_data(self, df):

        for _, row in df.iterrows():

            sql = """
            INSERT INTO weather_table(city, temperature, humidity, weather)
            VALUES (%s, %s, %s, %s)
            """

            values = (
                row["city"],
                row["temperature"],
                row["humidity"],
                row["weather"]
            )

            self.cursor.execute(sql, values)

        self.conn.commit()

    def fetch_data(self):

        self.cursor.execute("SELECT * FROM weather_table")

        return self.cursor.fetchall()


