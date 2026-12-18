"""Measure repeated track IDs before splitting a local Spotify table."""
import csv
import sys
from collections import Counter
from pathlib import Path


def audit(path):
    ids = Counter()
    genres = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            if not row["track_id"] or not 0 <= int(row["popularity"]) <= 100:
                raise ValueError("A track ID or popularity value is invalid")
            ids[row["track_id"]] += 1
            genres.add(row["track_genre"])
    if not ids:
        raise ValueError("Expected a table with data rows")
    return sum(ids.values()), len(ids), sum(n > 1 for n in ids.values()), len(genres)


if __name__ == "__main__":
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "spotify_dataset.csv")
    rows, tracks, repeated, genres = audit(path)
    print(f"{rows:,} rows | {tracks:,} IDs | {repeated:,} repeated IDs | {genres:,} genres")
