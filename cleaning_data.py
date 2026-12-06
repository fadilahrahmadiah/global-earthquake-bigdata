import time
import pandas as pd
from google.cloud import bigquery

PROJECT_ID = "bigdata-earthquake"
DATASET_ID = "earthquake_data"
SOURCE_TABLE = f"{PROJECT_ID}.{DATASET_ID}.earthquake_filtered"
TARGET_TABLE = f"{PROJECT_ID}.{DATASET_ID}.earthquake_clean"

start_time = time.time()
client = bigquery.Client(project=PROJECT_ID)

df = client.query(f"SELECT * FROM `{SOURCE_TABLE}`").to_dataframe()

awal_baris = len(df)
awal_missing_sel = int(df.isna().sum().sum())
awal_missing_pct = (awal_missing_sel / df.size) * 100 if df.size else 0.0
awal_duplikat = int(df["id"].duplicated().sum()) if "id" in df.columns else int(df.duplicated().sum())

awal_out_of_range = int(
    (
        (~df["latitude"].between(-90, 90))
        | (~df["longitude"].between(-180, 180))
        | (df["depth"].notna() & (df["depth"] < 0))
        | (df["mag"].notna() & (df["mag"] < 2.5))
    ).sum()
)

if "id" in df.columns:
    df = df.drop_duplicates(subset=["id"], keep="first")
df = df.drop_duplicates().copy()
setelah_dedup = len(df)

df["time"] = pd.to_datetime(df["time"], format="mixed", utc=True, errors="coerce")
df = df.dropna(subset=["time", "latitude", "longitude", "mag", "depth"]).copy()

df = df[
    df["latitude"].between(-90, 90)
    & df["longitude"].between(-180, 180)
    & (df["depth"] >= 0)
    & (df["mag"] >= 2.5)
].copy()
setelah_validasi = len(df)

if "place" in df.columns:
    df["place"] = df["place"].fillna("Unknown")

if "magType" in df.columns:
    df["magType"] = df["magType"].fillna("unknown")

if "depth_category" in df.columns and df["depth_category"].isna().any():
    bins = [-float("inf"), 70, 300, float("inf")]
    labels = ["Shallow (0-70km)", "Intermediate (70-300km)", "Deep (300-700km)"]
    filled_dc = pd.cut(df.loc[df["depth_category"].isna(), "depth"], bins=bins, labels=labels, right=False)
    df.loc[df["depth_category"].isna(), "depth_category"] = filled_dc.astype(str)

job_config = bigquery.LoadJobConfig(write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE)
client.load_table_from_dataframe(df, TARGET_TABLE, job_config=job_config).result()

elapsed_sec = time.time() - start_time
akhir_baris = len(df)
akhir_missing_sel = int(df.isna().sum().sum())
akhir_missing_pct = (akhir_missing_sel / df.size) * 100 if df.size else 0.0
akhir_duplikat = int(df["id"].duplicated().sum()) if "id" in df.columns else int(df.duplicated().sum())
akhir_out_of_range = int(
    (
        (~df["latitude"].between(-90, 90))
        | (~df["longitude"].between(-180, 180))
        | (df["depth"] < 0)
        | (df["mag"] < 2.5)
    ).sum()
)
mem_clean_mb = df.memory_usage(deep=True).sum() / (1024 * 1024)

print("=== RINGKASAN CLEANING (BAB 5) ===")
print(f"Tabel sumber          : {SOURCE_TABLE}")
print(f"Tabel target          : {TARGET_TABLE}")
print(f"Baris awal            : {awal_baris:,}")
print(f"Setelah deduplikasi   : {setelah_dedup:,} (terhapus {awal_baris - setelah_dedup:,})")
print(f"Setelah validasi      : {setelah_validasi:,} (terhapus {setelah_dedup - setelah_validasi:,})")
print(f"Baris akhir           : {akhir_baris:,}")
print(f"Missing sel (%)       : {awal_missing_pct:.4f}% -> {akhir_missing_pct:.4f}%")
print(f"Duplikat              : {awal_duplikat:,} -> {akhir_duplikat:,}")
print(f"Di luar rentang       : {awal_out_of_range:,} -> {akhir_out_of_range:,}")
print(f"Estimasi memori akhir : {mem_clean_mb:.2f} MB")
print(f"Waktu eksekusi        : {elapsed_sec:.2f} detik")

df.info()