from google.cloud import bigquery

PROJECT_ID = "bigdata-earthquake"
DATASET_ID = "earthquake_data"
SOURCE_TABLE = f"{PROJECT_ID}.{DATASET_ID}.earthquake"
TARGET_TABLE = f"{PROJECT_ID}.{DATASET_ID}.earthquake_filtered"

client = bigquery.Client(project=PROJECT_ID)

before_rows = list(client.query(f"SELECT COUNT(*) AS n FROM `{SOURCE_TABLE}`").result())[0].n
before_cols = list(
    client.query(
        f"""
        SELECT COUNT(*) AS c
        FROM `{PROJECT_ID}.{DATASET_ID}.INFORMATION_SCHEMA.COLUMNS`
        WHERE table_name = 'earthquake'
        """
    ).result()
)[0].c

query = f"""
CREATE OR REPLACE TABLE `{TARGET_TABLE}` AS
SELECT
  * EXCEPT (nst, gap, dmin, rms, updated, status)
FROM `{SOURCE_TABLE}`
"""
client.query(query).result()

after_rows = list(client.query(f"SELECT COUNT(*) AS n FROM `{TARGET_TABLE}`").result())[0].n
after_cols = list(
    client.query(
        f"""
        SELECT COUNT(*) AS c
        FROM `{PROJECT_ID}.{DATASET_ID}.INFORMATION_SCHEMA.COLUMNS`
        WHERE table_name = 'earthquake_filtered'
        """
    ).result()
)[0].c

print(f"Tabel sumber : {SOURCE_TABLE} ({before_rows:,} baris, {before_cols} kolom)")
print(f"Tabel hasil  : {TARGET_TABLE} ({after_rows:,} baris, {after_cols} kolom)")