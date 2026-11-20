from functools import lru_cache

import requests

HEADERS = {"User-Agent": "Silvertree/1.0 (20012@silvertree.com)"}
IMG = "https://cdn.cloudflare.steamstatic.com/steam/apps/{}/header.jpg"
STORE = "https://store.steampowered.com/app/{}"


# clean up file. Responsible for having the games data presented in a canonical
# context that the down stream funcitons rely on
def fetch_games_data():

    url = "https://www.cheapshark.com/api/1.0/deals"
    params = {"storeID": 1, "upperPrice": 15}
    headers = {"User-Agent": "Silvertree/1.0 (20012@silvertree.com)"}

    response = requests.get(url, params=params, headers=headers, timeout=10)
    response.raise_for_status()
    return response.json()


@lru_cache(maxsize=1)
def cheapshark_games_data():
    games = []
    for game in fetch_games_data():
        sale, normal = float(game["salePrice"]), float(game["normalPrice"])
        games.append(
            {
                "title": game["title"],
                "salePrice": sale,
                "normalPrice": normal,
                "on_sale": sale < normal,
                "discount_pct": round(float(game["savings"])),
                "thumb": game["thumb"],
                "image": IMG.format(game["steamAppID"]),
                "rating": game["steamRatingText"],  # can be None
                "store_url": STORE.format(game["steamAppID"]),
            }
        )
    return games
