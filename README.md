# HRConnect User Activity Data Cleaning

This project creates a deliberately messy sample user sign-up/activity export and cleans it with pandas.

## Files
- `data/raw_user_activity.csv`: 35 raw sample rows with duplicate user IDs, missing values, and mixed date formats.
- `clean_data.py`: cleaning script.
- `data/cleaned_user_activity.csv`: generated output after running the script.

## Run
```bash
python -m pip install -r requirements.txt
python clean_data.py
```

Cleaning policy:
- Missing text values are replaced with `Unknown`.
- Exact duplicate rows are removed.
- For repeated `user_id` values, the last row in the export is retained.
- Date columns are parsed with mixed-format support and written as `YYYY-MM-DD HH:MM:SS`.
- Missing or unparseable dates remain blank in the cleaned CSV.
