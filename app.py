from flask import Flask, render_template, request
import requests

app = Flask(__name__)
API_KEY = "ee69aea5a22e6c474bded16872189b52" # Replace with your active key

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_weather", methods=["POST"])
def get_weather():
    city = request.form["city"]
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()

# Check for errors returned by OpenWeatherMap

        if data.get("cod") != 200:
            return render_template("index.html", error=data.get("message", "API error"))
        weather_info = {

        "city": data["name"],
        "temp": data["main"]["temp"],
        "feels": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["main"],
        "desc": data["weather"][0]["description"]
        }

        return render_template("index.html", weather=weather_info)

    except Exception as e:
        return render_template("index.html", error=str(e))

if __name__ == "__main__":
    app.run(debug=True)