from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

from data.parta_data import games_data
from data.partc_data import cheapshark_games_data

templates = Jinja2Templates(directory="static")

app = FastAPI()
BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
# %%


# PART A
# filter games on sale, compute discount percentage, and find the cheapest game,
# search and find title case insensitively
def list_games(title_search: str | None = None):
    query = (title_search or "").lower()
    on_sale, normal_price = [], []
    for game in games_data():
        if query not in game["title"].lower():
            continue
        (on_sale if game["on_sale"] else normal_price).append(game)
    return on_sale, normal_price


def list_cheapshark_games(title_search: str | None = None):
    query = (title_search or "").lower()
    matches = [game for game in games_data() if query in game["title"].lower()]
    on_sale = [game for game in matches if game["on_sale"]]
    return on_sale, matches


@app.get("/", response_class=HTMLResponse)
async def root(request: Request, search_query: str | None = None):
    on_sale, normal_price = list_games(search_query)
    return templates.TemplateResponse(
        request,
        context={
            "on_sale": on_sale,
            "normal_price": normal_price,
            "search_query": search_query,
        },
        name="partb.html",
    )


@app.get("/partc", response_class=HTMLResponse)
async def partc(request: Request, search_query: str | None = None):
    on_sale, games = list_cheapshark_games(search_query)
    return templates.TemplateResponse(
        request,
        context={"on_sale": on_sale, "games": games, "search_query": search_query},
        name="partc.html",
    )
