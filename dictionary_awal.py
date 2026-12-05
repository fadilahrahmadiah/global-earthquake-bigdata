import pandas as pd
from google.cloud import bigquery

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

PROJECT_ID = "bigdata-earthquake"
DATASET_ID = "earthquake_data"
TABLE_ID = "earthquake"

client = bigquery.Client(project=PROJECT_ID)
query = f"""
SELECT *
FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}`
"""

df = client.query(query).to_dataframe()

print("Ukuran (baris, kolom):", df.shape)
print("Daftar kolom          :", list(df.columns))

df.info()
print(df.tail(5))