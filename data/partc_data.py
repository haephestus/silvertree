import requests

url = "https://www.cheapshark.com/api/1.0/deals"
params = {"storeID": 1, "upperPrice": 15}
headers = {"User-Agent": "Silvertree/1.0 (20012@silvertree.com)"}

response = requests.get(url, params=params, headers=headers, timeout=10)
response.raise_for_status()
deals = response.json()
print(deals[:2])
