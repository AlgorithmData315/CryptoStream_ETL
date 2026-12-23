# CryptoStream ETL
### Real-Time Cryptocurrency Data Collection, Processing and Storage Using ETL

## Project Overview

CryptoStream ETL is a lightweight and automated cryptocurrency data engineering pipeline designed to collect, transform, and store cryptocurrency market data.

The project uses the CoinGecko API to extract the latest available cryptocurrency market information. Python is used to process and structure the extracted data, while PostgreSQL stores the transformed records for reliable access and further analysis.

The pipeline follows the Extract, Transform, and Load (ETL) process, providing an organized approach to cryptocurrency market data management.

## Objectives

- **Data Extraction:** Collect cryptocurrency market data automatically using the CoinGecko API.
- **Data Transformation:** Clean, process, and convert raw API responses into a structured format using Python.
- **Database Integration:** Store transformed cryptocurrency records in PostgreSQL.
- **Performance and Scalability:** Evaluate pipeline execution and explore future cloud deployment.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Source | CoinGecko API |
| Data Processing | Python |
| Database | PostgreSQL |
| Database Connectivity | psycopg2 |
| Environment Configuration | python-dotenv |
| Development Environment | GitHub Codespaces |
| Version Control | Git and GitHub |

## ETL Workflow

The project follows four main stages:

1. **Extract:** Fetch cryptocurrency market data from the CoinGecko API.
2. **Transform:** Process the raw response and organize the required fields into structured records.
3. **Load:** Connect to PostgreSQL and insert or update the processed records.
4. **Monitor:** Display pipeline execution progress and verify the records stored in the database.

### Workflow Architecture

```text
       CoinGecko API
              |
              v
       Data Extraction
         (extract.py)
              |
              v
      Data Transformation
        (transform.py)
              |
              v
       Data Loading
          (load.py)
              |
              v
       PostgreSQL DB
              |
              v
      Stored Market Data
```

## Cryptocurrency Data

The current implementation collects market information for:

- Bitcoin (BTC)
- Ethereum (ETH)
- Solana (SOL)

The pipeline processes the following attributes:

| Attribute | Description |
|---|---|
| coin_id | Unique cryptocurrency identifier |
| name | Cryptocurrency name |
| symbol | Cryptocurrency symbol |
| current_price | Latest available market price |
| market_cap | Market capitalization |
| total_volume | Trading volume |
| price_change_24h | Price change over 24 hours |
| market_cap_rank | Market capitalization ranking |
| extracted_at | Data extraction timestamp |

## Project Structure

```text
CryptoStream_ETL/
│
├── config/
│   └── config.py
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
│
├── db_connection.py
├── extract.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AlgorithmData315/CryptoStream_ETL.git
```

### 2. Navigate to the Project Directory

```bash
cd CryptoStream_ETL
```

### 3. Create and Activate a Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory using the following structure:

```env
DB_HOST=localhost
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_PORT=5432
```

Update the values according to your PostgreSQL configuration.

**Important:** Keep your `.env` file private. Do not commit database credentials or passwords to GitHub.

### 6. Run the ETL Pipeline

```bash
python src/pipeline.py
```

The pipeline executes the extraction, transformation, and loading stages.

## Database

PostgreSQL is used as the storage layer for the processed cryptocurrency market data.

The project stores records in the `crypto_market_data` table. The `coin_id` field is used as the primary key, and the loading process supports inserting new records and updating existing records.

To view the stored data, execute:

```sql
SELECT
    coin_id,
    name,
    symbol,
    current_price,
    market_cap,
    total_volume,
    price_change_24h,
    extracted_at
FROM crypto_market_data;
```

## Current Implementation Status

- [x] CoinGecko API integration
- [x] Cryptocurrency data extraction
- [x] Data transformation using Python
- [x] PostgreSQL database connectivity
- [x] Data insertion and update operations
- [x] Integrated ETL pipeline execution
- [ ] Automated scheduled execution
- [ ] Cloud deployment
- [ ] Performance benchmarking and resource evaluation

## Future Enhancements

- Deploy the ETL pipeline in a cloud environment.
- Implement scheduled data extraction for periodic updates.
- Improve error handling and logging.
- Evaluate execution time and resource utilization.
- Extend the pipeline to support additional cryptocurrencies and data sources.

## Project Purpose

CryptoStream ETL demonstrates the practical implementation of data engineering concepts through API-based data extraction, Python-based transformation, and relational database integration. It provides a foundation for building scalable cryptocurrency data processing systems.

## Author

**Kunali Ajay Nagpurkar**

Third-Year Computer Science Engineering Student

GitHub: [AlgorithmData315](https://github.com/AlgorithmData315)

---

*This project is developed for learning and demonstrating practical ETL and data engineering concepts.*