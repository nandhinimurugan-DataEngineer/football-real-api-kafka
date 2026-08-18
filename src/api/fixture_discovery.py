import os
import requests
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("API_FOOTBALL_KEY")

BASE_URL = "https://v3.football.api-sports.io"

HEADERS = {
    "x-apisports-key": API_KEY
}


def discover_fixtures(date):
    """
    Discover football fixtures for a given date.
    """

    url = f"{BASE_URL}/fixtures"

    params = {
        "date": date
    }

    response = requests.get(
        url,
        headers=HEADERS,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    fixtures = data.get("response", [])

    print("Fixtures discovered:", len(fixtures))

    return fixtures


if __name__ == "__main__":

    date = "2026-08-17"

    fixtures = discover_fixtures(date)

    for fixture in fixtures:

        fixture_id = fixture["fixture"]["id"]

        home_team = fixture["teams"]["home"]["name"]
        away_team = fixture["teams"]["away"]["name"]

        status = fixture["fixture"]["status"]["short"]

        print(
            f"Fixture ID: {fixture_id} | "
            f"{home_team} vs {away_team} | "
            f"Status: {status}"
        )