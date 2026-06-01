import sys
import requests

# gets the current weather for a city. uses open-meteo so no api key needed.
# first i turn the city name into lat/lon, then ask for the weather there.

GEO = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST = "https://api.open-meteo.com/v1/forecast"

# the api gives a number code, this maps it to a word
CODES = {
    0: "clear", 1: "mostly clear", 2: "partly cloudy", 3: "overcast",
    45: "foggy", 48: "foggy", 51: "drizzle", 61: "rain", 63: "rain",
    65: "heavy rain", 71: "snow", 73: "snow", 80: "showers", 95: "thunderstorm",
}


def geocode(city):
    # ask the geocoding api for the top match of the city name
    r = requests.get(GEO, params={"name": city, "count": 1})
    r.raise_for_status()
    data = r.json().get("results")
    if not data:
        return None
    top = data[0]
    return top["latitude"], top["longitude"], top["name"], top.get("country", "")


def get_weather(lat, lon):
    # now grab the current weather for those coords
    r = requests.get(FORECAST, params={
        "latitude": lat, "longitude": lon, "current_weather": True,
    })
    r.raise_for_status()
    return r.json()["current_weather"]


def main():
    if len(sys.argv) < 2:
        print("usage: python weather.py <city>")
        return

    city = " ".join(sys.argv[1:])
    found = geocode(city)
    if not found:
        print(f"couldnt find '{city}'")
        return

    lat, lon, name, country = found
    w = get_weather(lat, lon)
    # turn the code into words, fall back to unknown
    desc = CODES.get(w["weathercode"], "unknown")
    print(f"{name}, {country}")
    print(f"  {w['temperature']}°C, {desc}, wind {w['windspeed']} km/h")


if __name__ == "__main__":
    main()
