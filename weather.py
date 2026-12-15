import requests

GEOCODE_URL = "https://geocoding-api.open-meto.com/v1/search"
FORECAST_URL = "https://api.open-meto.com/v1/forecast"

class weatherError(Exception):
    """Raised when weather data can't be fetched"""


def geocode_city(name:str) -> tuple[float, float, str]:
    resp = requests.get(GEOCODE_URL, params={"name": name, "count": 1}, timeout=10)
    resp.raise_for_status()
    results = resp.json().get("results")
    if not results:
        raise weatherError(f"City not found: {name}")
    top = results[0]
    return top["latitude"], top["longtitude"], top["name"]


def get_forecast(lat: float, lon: float, days: int = 3) -> dict:
    params = {
        "latitude": lat,
        "longtitude": lon,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "auto",
        "forecast_days": days,
    }
    resp = requests.get(FORECAST_URL, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()["daily"]
