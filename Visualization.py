from flask import Flask, send_file
import pandas as pd
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route("/")
def generate_graph():

    # Create data
    data = {
        "city": ["Chennai", "Mumbai", "Delhi"],
        "temperature": [31.45, 29.80, 33.20]
    }

    # Convert to DataFrame
    df = pd.DataFrame(data)

    # Create graph
    plt.figure(figsize=(6, 4))
    plt.plot(df["city"], df["temperature"], marker='o')

    # Labels and title
    plt.title("Temperature Trend")
    plt.xlabel("City")
    plt.ylabel("Temperature (°C)")

    # Save graph
    graph_path = "weather_graph.png"
    plt.savefig(graph_path)

    # Close plot to avoid memory issues
    plt.close()

    # Return image
    return send_file(graph_path, mimetype='image/png')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)