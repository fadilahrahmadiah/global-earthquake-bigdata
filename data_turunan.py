import pandas as pd
from google.cloud import bigquery

PROJECT_ID = "bigdata-earthquake"
DATASET_ID = "earthquake_data"
SOURCE_TABLE = f"{PROJECT_ID}.{DATASET_ID}.earthquake_clean"
TARGET_TABLE = f"{PROJECT_ID}.{DATASET_ID}.earthquake_analytics"

client = bigquery.Client(project=PROJECT_ID)

df = client.query(f"SELECT * FROM `{SOURCE_TABLE}`").to_dataframe()

decade_num = (df["year"] // 10) * 10
df["decade"] = decade_num.astype(str) + "s"

place_str = df["place"].fillna("").astype(str).str.strip()
has_comma = place_str.str.contains(",", na=False)
extracted_region = place_str.str.rsplit(",", n=1).str[-1].str.strip()

df["region"] = "Unknown"
mask_valid_region = has_comma & (extracted_region != "")
df.loc[mask_valid_region, "region"] = extracted_region[mask_valid_region]

region_mapping = {
    "CA": "California",
    "MX": "Mexico",
    "NV": "Nevada",
    "AK": "Alaska",
    "AZ": "Arizona",
    "HI": "Hawaii",
    "OK": "Oklahoma",
    "OR": "Oregon",
    "WY": "Wyoming",
    "WA": "Washington",
    "UT": "Utah",
    "KS": "Kansas",
    "ID": "Idaho",
    "MT": "Montana",
    "MO": "Missouri",
    "CO": "Colorado",
    "NM": "New Mexico",
    "TX": "Texas",
    "MN": "Minnesota",
    "TN": "Tennessee",
    "NE": "Nebraska",
}
df["region"] = df["region"].replace(region_mapping)

job_config = bigquery.LoadJobConfig(
    write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE
)
client.load_table_from_dataframe(
    df, TARGET_TABLE, job_config=job_config
).result()

print(f"Total baris: {len(df):,}, total kolom: {len(df.columns)}")