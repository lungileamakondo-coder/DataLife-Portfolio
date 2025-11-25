import kagglehub
from pathlib import Path
import shutil

def main():
    download_path = kagglehub.dataset_download("slwessels/crime-statistics-for-south-africa")
    download_path = Path(download_path)
    print("Downloaded to:", download_path)

    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)

    csv_files = list(download_path.rglob("*.csv"))
    print("Found CSVs:", csv_files)

    if csv_files:
        src = csv_files[0]
        dst = data_dir / "SA_Crime_Full.csv"
        shutil.copy2(src, dst)
        print("Copied to:", dst)
    else:
        print("No CSV found.")

if __name__ == "__main__":
    main()
