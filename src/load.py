
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db_connection import get_connection


def load_crypto_data(transformed_data):
    if not transformed_data:
        print("No data available to load.")
        return

    connection = get_connection()

    if connection is None:
        print("Database connection unavailable.")
        return

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS crypto_market_data (
                coin_id VARCHAR(100) PRIMARY KEY,
                name VARCHAR(100),
                symbol VARCHAR(20),
                current_price NUMERIC,
                market_cap BIGINT,
                total_volume BIGINT,
                price_change_24h NUMERIC,
                market_cap_rank INTEGER,
                extracted_at TIMESTAMP WITH TIME ZONE
            );
        """)

        insert_query = """
            INSERT INTO crypto_market_data (
                coin_id, name, symbol, current_price,
                market_cap, total_volume, price_change_24h,
                market_cap_rank, extracted_at
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (coin_id)
            DO UPDATE SET
                name = EXCLUDED.name,
                symbol = EXCLUDED.symbol,
                current_price = EXCLUDED.current_price,
                market_cap = EXCLUDED.market_cap,
                total_volume = EXCLUDED.total_volume,
                price_change_24h = EXCLUDED.price_change_24h,
                market_cap_rank = EXCLUDED.market_cap_rank,
                extracted_at = EXCLUDED.extracted_at;
        """

        for record in transformed_data:
            cursor.execute(insert_query, (
                record["coin_id"],
                record["name"],
                record["symbol"],
                record["current_price"],
                record["market_cap"],
                record["total_volume"],
                record["price_change_24h"],
                record["market_cap_rank"],
                record["extracted_at"]
            ))

        connection.commit()

        print("Data loaded successfully!")
        print("Records loaded:", len(transformed_data))

    except Exception as error:
        connection.rollback()
        print("Data loading failed:", error)

    finally:
        cursor.close()
        connection.close()
