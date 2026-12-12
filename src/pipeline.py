
from extract import extract_crypto_data
from transform import transform_crypto_data
from load import load_crypto_data


def run_pipeline():
    print("\n===== CryptoStream ETL Started =====")

    # Step 1: Extract
    raw_data = extract_crypto_data()

    if not raw_data:
        print("Pipeline stopped: No data extracted.")
        return

    # Step 2: Transform
    transformed_data = transform_crypto_data(raw_data)

    if not transformed_data:
        print("Pipeline stopped: No valid data to load.")
        return

    # Step 3: Load
    load_crypto_data(transformed_data)

    print("===== CryptoStream ETL Completed =====")


if __name__ == "__main__":
    run_pipeline()
