from pathlib import Path
import pandas as pd

# Resolve paths relative to this script so it works from any terminal directory.
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RAW_FILE = DATA_DIR / "raw_user_activity.csv"
CLEAN_FILE = DATA_DIR / "cleaned_user_activity.csv"

def clean_user_activity():
    # 1. Load the raw export.
    df = pd.read_csv(RAW_FILE)

    print(f"Rows before cleaning: {len(df)}")
    print("\nMissing values before cleaning:")
    print(df.isnull().sum())

    # 2. Standardize text fields and fill missing values.
    text_columns = ["full_name", "email", "department"]
    for column in text_columns:
        df[column] = df[column].fillna("Unknown").astype(str).str.strip()

    # 3. Remove exact duplicate rows, then keep the latest row per user_id.
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset=["user_id"], keep="last")

    # 4. Parse mixed date formats. Invalid/missing timestamps become NaT.
    date_columns = ["signup_date", "activity_timestamp"]
    for column in date_columns:
        parsed = pd.to_datetime(
            df[column],
            format="mixed",
            dayfirst=True,
            errors="coerce"
        )
        # ISO-style output. Missing dates remain blank in the resulting CSV.
        df[column] = parsed.dt.strftime("%Y-%m-%d %H:%M:%S")

    # 5. Save the cleaned export.
    df = df.sort_values("user_id").reset_index(drop=True)
    df.to_csv(CLEAN_FILE, index=False)

    print(f"\nRows after cleaning: {len(df)}")
    print("\nMissing values after cleaning:")
    print(df.isnull().sum())
    print(f"\nCleaned file saved to: {CLEAN_FILE}")

if __name__ == "__main__":
    clean_user_activity()
