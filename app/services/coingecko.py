import requests

URL = (
    "https://api.coingecko.com/api/v3/coins/markets"
)

params = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 10,
    "page": 1
}


def get_market_data():

    response = requests.get(
        URL,
        params=params
    )

    return response.json()

