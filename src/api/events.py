import os

import requests
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("API_FOOTBALL_KEY")

BASE_URL = "https://v3.football.api-sports.io"


def get_fixture_events(fixture_id):

    url = f"{BASE_URL}/fixtures/events"

    headers = {
        "x-apisports-key": api_key
    }

    params = {
        "fixture": fixture_id
    }

    response = requests.get(
        url,
        headers=headers,
        params=params
    )

    response.raise_for_status()

    data = response.json()

    return data["response"]


if __name__ == "__main__":

    fixture_id = 1602973

    events = get_fixture_events(fixture_id)

    print("Total Events:", len(events))

    for event in events:

        print("--------------------------------")
        print("Minute:", event["time"]["elapsed"])
        print("Event Type:", event["type"])
        print("Detail:", event["detail"])
        print("Team:", event["team"]["name"])

        if event["player"]:
            print("Player:", event["player"]["name"])

        if event["assist"]:
            print("Assist:", event["assist"]["name"])