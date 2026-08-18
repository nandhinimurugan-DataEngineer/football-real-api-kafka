import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_FOOTBALL_KEY")

url = "https://v3.football.api-sports.io/fixtures"

headers = {
    "x-apisports-key": api_key
}

params = {
    "date": "2026-08-13"
}

response = requests.get(
    url,
    headers=headers,
    params=params
)

print("Status Code:", response.status_code)

data = response.json()

print("Total Fixtures:", data["results"])

for match in data["response"]:

    fixture = match["fixture"]
    league = match["league"]
    teams = match["teams"]
    goals = match["goals"]

    print("--------------------------------")
    print("Fixture ID:", fixture["id"])
    print("League:", league["name"])
    print("Country:", league["country"])
    print("Home Team:", teams["home"]["name"])
    print("Away Team:", teams["away"]["name"])
    print("Date:", fixture["date"])
    print("Status:", fixture["status"]["long"])
    print("Home Score:", goals["home"])
    print("Away Score:", goals["away"])