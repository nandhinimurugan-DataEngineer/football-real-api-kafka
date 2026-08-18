import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_FOOTBALL_KEY")

url = "https://v3.football.api-sports.io/status"

headers = {
    "x-apisports-key": api_key
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print("Response:")
print(response.json())