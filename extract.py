import requests
import json

RESOURCE_URL = "https://api.open-meteo.com/v1/forecast"

MAX_RETRIES = 5


def extract_data():

    params = {
        "latitude": 13.0827,   # Chennai
        "longitude": 80.2707,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "wind_speed_10m"
        )
    }

    response = None

    for attempt in range(1, MAX_RETRIES + 1):

        try:

            print(f"Attempt {attempt}/{MAX_RETRIES}")

            response = requests.get(
                RESOURCE_URL,
                params=params,
                timeout=15
            )

            print(
                f"Status Code: {response.status_code}"
            )

            if response.status_code == 200:
                print("Request successful")
                break

            print(response.text)

        except requests.RequestException as e:

            print(
                f"Request Exception: {e}"
            )

    if response is None:
        raise Exception(
            "No response received."
        )

    if response.status_code != 200:
        raise Exception(
            f"API failed after {MAX_RETRIES} attempts."
        )

    data = response.json()

    with open(
        "raw_data.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )

    print("\nTop-level keys:")
    print(list(data.keys()))

    print("\nCurrent Weather:")
    print(data["current"])

    print("\nSaved to raw_data.json")

    return data


if __name__ == "__main__":
    extract_data()