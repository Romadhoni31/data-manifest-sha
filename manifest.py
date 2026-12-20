import csv
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def count_csv_rows(path: Path) -> int:
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    return max(0, len(rows) - 1)


def build_manifest(paths: list[str]) -> dict:
    entries = []
    for raw in paths:
        p = Path(raw)
        item = {
            "file": str(p),
            "bytes": p.stat().st_size,
            "sha256": file_sha256(p),
        }
        if p.suffix.lower() == ".csv":
            item["rows"] = count_csv_rows(p)
        entries.append(item)
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "files": entries,
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python manifest.py file1.csv [file2.csv ...]")
        sys.exit(1)
    print(json.dumps(build_manifest(sys.argv[1:]), indent=2))


if __name__ == "__main__":
    main()
