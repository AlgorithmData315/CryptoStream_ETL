
from datetime import datetime, timezone


def transform_crypto_data(raw_data):
    if not raw_data:
        print("No data available for transformation.")
        return []

    transformed_data = []

    for coin in raw_data:
        try:
            record = {
                "coin_id": coin["id"],
                "name": coin["name"],
                "symbol": coin["symbol"].upper(),
                "current_price": float(coin["current_price"]),
                "market_cap": coin.get("market_cap"),
                "total_volume": coin.get("total_volume"),
                "price_change_24h": coin.get("price_change_24h"),
                "market_cap_rank": coin.get("market_cap_rank"),
                "extracted_at": datetime.now(timezone.utc)
            }

            transformed_data.append(record)

        except (KeyError, TypeError, ValueError) as error:
            print(f"Skipping invalid record: {error}")

    print("Transformation completed!")
    print("Records transformed:", len(transformed_data))

    return transformed_data
