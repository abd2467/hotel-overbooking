"""Download the hotel bookings CSV into data/raw/hotels.csv.

Source and citation: see DATA_REGISTER.md.
Run from the repo root:  python src/download_data.py
"""

# --- Imports ---
# urllib is part of the Python standard library, so no extra install is needed.
from pathlib import Path
from urllib.request import urlretrieve

# --- Settings ---
# WHAT: the URL of the file and where to save it.
# WHY: keeping them at the top makes them easy to find and change in one place.
# The URL is the TidyTuesday copy listed in DATA_REGISTER.md.
URL = (
    "https://raw.githubusercontent.com/rfordatascience/tidytuesday/"
    "main/data/2020/2020-02-11/hotels.csv"
)
# Build the path from this file's location (src/ -> repo root -> data/raw),
# so the script works no matter which folder it is run from.
REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH = REPO_ROOT / "data" / "raw" / "hotels.csv"


def main():
    # --- Skip if already downloaded ---
    # WHAT: stop early if the file is already on disk.
    # WHY: avoids re-downloading ~16 MB every run and keeps our copy stable.
    if OUTPUT_PATH.exists():
        print(f"File already exists, skipping download: {OUTPUT_PATH}")
    else:
        # --- Download ---
        # WHAT: make sure data/raw/ exists, then save the file there.
        # WHY: a fresh clone may not have the folder yet.
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        print(f"Downloading {URL}")
        urlretrieve(URL, OUTPUT_PATH)
        print(f"Saved to {OUTPUT_PATH}")

    # --- Sanity check ---
    # WHAT: print the file size and the number of data rows.
    # WHY: a quick way to spot a failed or partial download.
    # We count lines and subtract 1 for the header row.
    size_mb = OUTPUT_PATH.stat().st_size / 1_000_000
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        n_rows = sum(1 for _ in f) - 1
    print(f"File size: {size_mb:.1f} MB")
    print(f"Data rows (excluding header): {n_rows:,} (expected 119,390)")


if __name__ == "__main__":
    main()
