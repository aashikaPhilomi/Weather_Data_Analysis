import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)

cursor = conn.cursor()

# Create Database
cursor.execute("""
CREATE DATABASE IF NOT EXISTS weather_db
""")

# Use Database
cursor.execute("""
USE weather_db
""")

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS db_ (

    city VARCHAR(50),

    temperature FLOAT,

    humidity INT,

    weather VARCHAR(100),

    timestamp DATETIME
)
""")

# Insert Data
cursor.execute("""
INSERT INTO db_ VALUES

('Chennai', 31.45, 70, 'clear sky', '2026-05-06 10:00:01'),

('Mumbai', 29.80, 75, 'few clouds', '2026-05-06 10:00:02'),

('Delhi', 33.20, 60, 'haze', '2026-05-06 10:00:03'),

('Chennai', 32.10, 72, 'sunny', '2026-05-06 12:00:01')
""")

# Drop Procedure if already exists
cursor.execute("""
DROP PROCEDURE IF EXISTS Summar
""")

# Create Stored Procedure
cursor.execute("""

CREATE PROCEDURE Summar()

BEGIN

    SELECT city,
           AVG(temperature) AS avg_temp,
           MAX(humidity) AS max_humidity

    FROM db_

    GROUP BY city;

END
""")

# Commit changes
conn.commit()

print("Database, Table, and Stored Procedure Created Successfully")

# Call Stored Procedure
cursor.callproc('Summar')

# Fetch Output
for result in cursor.stored_results():

    rows = result.fetchall()

    print("\nWeather Summary Output:\n")

    for row in rows:

        print(row)

# Close Connection
cursor.close()

conn.close()