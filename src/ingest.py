import requests
import os
import psycopg2
from psycopg2.extras import execute_values
from parse_entities import parse_entities

# The index URL for the Ukraine War and Sanctions dataset
INDEX_URL = "https://data.opensanctions.org/datasets/latest/ua_war_sanctions/index.json"
DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")

# PostgreSQL connection configuration
DB_CONFIG = {
    "dbname": DB_NAME,
    "user": DB_USER,
    "password": DB_PASS,
    "host": DB_HOST,
    "port": 5432
}

def get_latest_data():
    # Getting the latest dataset url
    print(f"Fetching index metadata from {INDEX_URL}")
    response = requests.get(INDEX_URL)
    data = response.json()
    url = data['resources'][0]['url']
    name = data['name']
    last_change = data['last_change']
    print(f"Dataset: {name} (Version: {last_change})")

    # Downloading the latest dataset
    filedir = f"{DATA_DIR}/{last_change}.json"
    print(f"Downloading file from {url} to {filedir}")
    response = requests.get(url)
    with open(filedir, 'wb') as f:
        f.write(response.content)
    print(f"File downloaded to {filedir}")
    return filedir

def upload_to_db(filepath):
    conn = None
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        print("Connected to the database")
        query = """
            INSERT INTO entities(id, caption, schema, is_target, first_seen, last_seen, last_change, properties)
            VALUES %s
            ON CONFLICT (id) DO UPDATE
            SET caption = EXCLUDED.caption,
                is_target = EXCLUDED.is_target,
                last_seen = EXCLUDED.last_seen,
                last_change = EXCLUDED.last_change,
                properties = EXCLUDED.properties;
        """
        execute_values(cursor, query, parse_entities(filepath), page_size=1000)
        conn.commit()
        print("Data uploaded to the database")
    except Exception as e:
        print(f"Error: {e}")
        if conn:
            conn.rollback()
    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    filedir = get_latest_data()
    upload_to_db(filedir)