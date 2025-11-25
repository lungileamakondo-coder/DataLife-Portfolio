"""
ingest.py

Universal CSV ingestion & cleaning script.

What it does:
- Reads all CSV files in data/raw/
- Cleans each file (dates, duplicates, basic fixes)
- Infers schema (column → data type)
- Builds a simple profile (rows, columns, missing values, duplicates)
- Saves:
    - Cleaned data as Parquet in data/clean/
    - Schema JSON in schemas/
    - Profile JSON in data/clean/
"""

# Import the pandas library for working with tabular data (tables)
import pandas as pd

# Import json so we can save Python dictionaries as .json files
import json

# Import os (not strictly needed here but often useful for path operations)
import os

# Path from pathlib gives us an easier way to work with filesystem paths
from pathlib import Path


def infer_schema(df: pd.DataFrame) -> dict:
    """
    Take a pandas DataFrame and return a dictionary
    mapping each column name to its data type.
    Example:
        {"id": "int64", "name": "object", "date": "datetime64[ns]"}
    """
    # Loop over all columns and their data types in the DataFrame,
    # convert each dtype to a string, and build a dictionary.
    schema = {col: str(dtype) for col, dtype in df.dtypes.items()}
    return schema


def summarize_data(df: pd.DataFrame) -> dict:
    """
    Build a simple summary (profile) of the DataFrame.
    Returns a dictionary with:
        - number of rows
        - number of columns
        - missing values per column
        - number of duplicate rows
    """
    summary = {
        # Total number of rows in the DataFrame
        "rows": len(df),

        # Total number of columns in the DataFrame
        "columns": df.shape[1],

        # Count of missing values per column, converted to a normal dict
        "missing_values": df.isna().sum().to_dict(),

        # Number of duplicated rows (True/False mask, then sum the Trues)
        "duplicates": int(df.duplicated().sum())
    }
    return summary


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply generic cleaning steps that are safe for most datasets:
    - Try to convert columns that look like dates into datetime
    - Try to convert object (string) columns into numeric where possible
    - Drop duplicate rows
    """
    # Try to detect and convert date-like columns
    for col in df.columns:
        # If the column name contains the word "date" (e.g. "Start_Date")
        if "date" in col.lower():
            # Convert to datetime, invalid parsing becomes NaT (Not a Time)
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # For all columns that are currently of type "object" (usually strings)
    for col in df.select_dtypes(include="object").columns:
        # Try to convert to numeric where possible.
        # If it fails, it will just leave the values as they are (errors="ignore").
        df[col] = pd.to_numeric(df[col], errors="ignore")

    # Remove any completely duplicate rows from the DataFrame
    df = df.drop_duplicates()

    # Return the cleaned DataFrame
    return df


def process_csv(input_path: str, output_dir: str, schema_dir: str) -> None:
    """
    Load a CSV file, clean it, infer its schema, create a summary profile,
    and save:
        - schema JSON in schema_dir
        - profile JSON in output_dir
        - cleaned data as Parquet in output_dir
    """
    # Convert the input path (string) to a Path object for easier handling
    input_path = Path(input_path)

    # Read the CSV file into a pandas DataFrame
    df = pd.read_csv(input_path)
    print(f"📥 Loaded: {input_path} → shape = {df.shape}")

    # Apply our generic cleaning function
    df = clean_dataframe(df)

    # Infer the schema of the cleaned DataFrame
    schema = infer_schema(df)

    # Build the output path for the schema JSON file
    schema_path = Path(schema_dir) / f"{input_path.stem}_schema.json"

    # Open the schema file and write the schema dictionary as pretty JSON
    with open(schema_path, "w") as f:
        json.dump(schema, f, indent=2)
    print(f"🧾 Schema saved to: {schema_path}")

    # Build the summary profile of the dataset
    profile = summarize_data(df)

    # Build the output path for the profile JSON file
    profile_path = Path(output_dir) / f"{input_path.stem}_profile.json"

    # Save the summary profile to JSON
    with open(profile_path, "w") as f:
        json.dump(profile, f, indent=2)
    print(f"📊 Profile saved to: {profile_path}")

    # Build the output path for the cleaned Parquet file
    clean_path = Path(output_dir) / f"{input_path.stem}_clean.parquet"

    # Save the cleaned DataFrame to a Parquet file (columnar, compressed format)
    df.to_parquet(clean_path, index=False)
    print(f"📦 Clean parquet saved to: {clean_path}")


def main():
    """
    Main entry point for the script.

    - Sets the folders for raw data, clean data, and schemas.
    - Loops through all CSV files in data/raw/
    - Calls process_csv() on each one.
    """
    # Define relative folder paths using Path
    raw_folder = Path("data/raw")
    clean_folder = Path("data/clean")
    schema_folder = Path("schemas")

    # Make sure output folders exist; create them if they don't
    clean_folder.mkdir(exist_ok=True)
    schema_folder.mkdir(exist_ok=True)

    # Loop over every .csv file in the raw data folder
    for csv_file in raw_folder.glob("*.csv"):
        print(f"\n🚀 Processing file: {csv_file}")
        # Process each CSV: clean it, generate schema & summary, and save outputs
        process_csv(
            input_path=str(csv_file),
            output_dir=str(clean_folder),
            schema_dir=str(schema_folder)
        )


# This ensures main() only runs when this file is executed directly,
# not when it's imported as a module somewhere else.
if __name__ == "__main__":
    main()
