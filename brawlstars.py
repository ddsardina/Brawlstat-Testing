import os

import requests
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
token = os.getenv("BRAWLSTARS_API_TOKEN")
if not token:
    raise SystemExit("BRAWLSTARS_API_TOKEN is missing from .env")


URL = "https://api.brawlstars.com/v1/players/%23PUYP0PL9/battlelog"
resp = requests.get(URL, headers={"Authorization": f"Bearer {token}"})
resp.raise_for_status()
battles = resp.json()
print(battles["items"][0])

URL = "https://api.brawlstars.com/v1/players/%23PUYP0PL9/battlelog"

client = MongoClient("mongodb://192.168.0.11:27017/")
collection = client["BrawlStats"]["BattlesTesting2"]

test_doc = {
	"players": [
    {"Player": "Daniel", "Favorite_Brawler": "Crow"},
    {"Player": "Gianqy","Favorite_Brawler": "Grom"}
    ]
}

#Adding multiple documents to DB
empty_array = []
for player in test_doc["players"]:
	empty_array.append(player)

#adding to collection
collection.insert_many(empty_array)