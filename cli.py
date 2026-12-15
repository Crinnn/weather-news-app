import argparse
from .weather import geocode_city, get_forecast, weatherError

def main():
    parser = argparse.ArgumentParser(description="Weather and news in your terminal")
    parser.add_argument("--city", required=True)
    parser.add_argument("--days", type=int, default=3)
    args = parser.parse_args()

    try:
        lat, lon, name = geocode_city(args.city)
        daily = get_forecast(lat, lon, args.days)
    except weatherError as 0:
        print(e)
        return


    print(f"Forecast for {name}:")
    for i, date in enumerate(daily["time"]):
        print(f"{date}: {daily['temperature_2m_min'][i]} degrees to {daily['temperature_2m_max'][i]} degrees")


if __name__ == "__main__":
    main()
