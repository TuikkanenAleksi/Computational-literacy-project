import pandas as pd
import os
from pathlib import Path

# --- 1. Define Base Paths ---
BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
DATA_FOLDER = PROJECT_ROOT / "data"
os.makedirs(DATA_FOLDER, exist_ok=True)
print(f"Project root identified as: {PROJECT_ROOT}")


# --- Helper function to process a wordcount CSV ---
def process_wordcount(file_path, start_year=1910, end_year=1930):
    df = pd.read_csv(file_path, sep=";")
    df['word'] = df['word'].str.lower()
    df_agg = df.groupby("word").sum()
    df_agg = df_agg.drop(index="σ", errors="ignore")
    df_agg = df_agg.drop(columns=["Yhteensä"], errors="ignore")

    df_long = df_agg.reset_index().melt(
        id_vars="word",
        var_name="year",
        value_name="frequency"
    )
    df_long["year"] = pd.to_numeric(df_long["year"].str.extract(r"(\d{4})")[0], errors='coerce')
    df_long.dropna(subset=['year'], inplace=True)
    df_long["year"] = df_long["year"].astype(int)
    df_period = df_long[(df_long["year"] >= start_year) & (df_long["year"] <= end_year)]
    df_yearly = df_period.groupby("year")["frequency"].sum().reset_index()
    return df_yearly


# --- 2. Process datasets ---
df_old = process_wordcount(DATA_FOLDER / "old_words.csv")
df_syntyneisyy = process_wordcount(DATA_FOLDER / "syntyneisyy.csv")
df_syntyvais = process_wordcount(DATA_FOLDER / "syntyväis.csv")

# Combine the two new datasets into one
df_new_combined = pd.merge(df_syntyneisyy, df_syntyvais, on="year", how="outer", suffixes=('_s', '_v')).fillna(0)
df_new_combined["frequency"] = df_new_combined["frequency_s"] + df_new_combined["frequency_v"]
df_new_combined = df_new_combined[["year", "frequency"]]

# --- 3. Load fertility data ---
df_fert = pd.read_csv(DATA_FOLDER / "fertility.csv", sep=";")
df_fert = df_fert.rename(columns={
    "Vuosi": "year",
    "Kokonaishedelmallisyysluku": "fertility_rate"
})
df_fert["year"] = df_fert["year"].astype(int)
df_fert_period = df_fert[(df_fert["year"] >= 1910) & (df_fert["year"] <= 1930)]

# --- 4. Load tokens per year ---
df_tokens = pd.read_csv(DATA_FOLDER / "tokens_per_year.csv", sep=";", header=None, names=["year", "total_tokens"])
df_tokens["year"] = df_tokens["year"].astype(int)


# --- 5. Normalize frequencies ---
def normalize(df_word, df_tokens, column_name):
    df = pd.merge(df_word, df_tokens, on="year", how="inner")
    df[column_name] = (df["frequency"] / df["total_tokens"]) * 1_000_000
    return df[["year", column_name]]


df_old_norm = normalize(df_old, df_tokens, "freq_old")
df_new_norm = normalize(df_new_combined, df_tokens, "freq_new")

# --- 6. Merge everything with fertility ---
df_final = pd.merge(df_fert_period, df_old_norm, on="year", how="left")
df_final = pd.merge(df_final, df_new_norm, on="year", how="left")

# --- 7. Save final data ---
OUTPUT_FILE_PATH = DATA_FOLDER / "final_data_normalized_1910_1930_separate_old_new.csv"
df_final.to_csv(OUTPUT_FILE_PATH, index=False)

print(f"Analysis complete. Final data saved to: {OUTPUT_FILE_PATH}")
print(df_final)