import json
from pathlib import Path


# clean up file. Responsible for having the games data presented in a canonical
# context that the down stream funcitons rely on
def games_data():

    games_list = []
    current_dir = Path(__file__).resolve().parent
    file_path = current_dir / "parta.json"

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read().strip()
        data = json.loads(content) if content else []

    for game in data:
        sale, normal = game["salePrice"], game["normalPrice"]
        game["on_sale"] = sale < normal
        game["discount_pct"] = round((1 - sale / normal) * 100, 1) if normal else 0.0
        games_list.append(game)
    return games_list
