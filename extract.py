
import requests
from datetime import datetime, timezone

def extract_crypto_data():
    url = "https://api.coingecko.com/api/v3/coins/markets"

    params = {
        "vs_currency": "usd",
        "ids": "bitcoin,ethereum,solana",
        "order": "market_cap_desc",
        "per_page": 3,
        "page": 1
    }

    try:
        response = requests.get(url, params=params, timeout=20)
        response.raise_for_status()

        data = response.json()

        print("Data extracted successfully!")
        print("Extraction time:", datetime.now(timezone.utc))

        for coin in data:
            print(
                coin["name"],
                "- Price: $",
                coin["current_price"]
            )

        return data

    except requests.exceptions.RequestException as error:
        print("API extraction failed:", error)
        return []


if __name__ == "__main__":
    crypto_data = extract_crypto_data()
    print("Total cryptocurrencies extracted:", len(crypto_data))
