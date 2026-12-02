"""Download La Liga (Spanish First Division) results from football-data.co.uk.

Saves one CSV per season into ./data, named like 2016-2017.csv, which is the
layout the notebook expects.
"""
import os
import urllib.request

FIRST_SEASON = 2016
LAST_SEASON = 2025  # season 2025-2026
URL = "https://www.football-data.co.uk/mmz4281/{code}/SP1.csv"

os.makedirs("data", exist_ok=True)

for start in range(FIRST_SEASON, LAST_SEASON + 1):
    end = start + 1
    code = f"{start % 100:02d}{end % 100:02d}"
    dest = os.path.join("data", f"{start}-{end}.csv")
    print(f"Downloading {start}-{end} -> {dest}")
    urllib.request.urlretrieve(URL.format(code=code), dest)

print("Done.")
