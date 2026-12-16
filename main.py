import json
from urllib.error import URLError
from urllib.request import urlopen

FEED_URL = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"


def main():
    try:
        with urlopen(FEED_URL, timeout=15) as response:
            feed = json.load(response)
    except (URLError, TimeoutError, json.JSONDecodeError) as error:
        raise SystemExit(f"Could not load the USGS earthquake feed: {error}")

    earthquakes = [
        event
        for event in feed["features"]
        if event["properties"].get("type") == "earthquake"
        and event.get("geometry")
    ]
    earthquakes.sort(key=lambda event: event["properties"]["time"], reverse=True)

    print("WorldPulse | Latest earthquakes\n")
    if not earthquakes:
        print("No earthquakes were returned by the feed.")
        return

    for event in earthquakes[:5]:
        properties = event["properties"]
        longitude, latitude, depth_km = event["geometry"]["coordinates"]
        magnitude = properties.get("mag")
        magnitude_label = f"M{magnitude:g}" if magnitude is not None else "M unknown"
        place = properties.get("place") or "Location unavailable"

        print(f"{magnitude_label} | {place}")
        print(f"  Lat {latitude:.2f}, Lon {longitude:.2f}, Depth {depth_km:.1f} km")


if __name__ == "__main__":
    main()