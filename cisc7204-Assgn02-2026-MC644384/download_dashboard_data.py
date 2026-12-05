"""Fetch the exact teaching datasets used by the submitted Dash projects."""

import hashlib
import json
from pathlib import Path
from urllib.request import urlopen


def main():
    root = Path(__file__).resolve().parent
    records = json.loads((root / "dashboard-datasets.json").read_text(encoding="utf-8"))
    downloaded = {}
    for record in records:
        path = root / record["path"]
        expected = record["sha256"]
        if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == expected:
            print(f"Verified {record['path']}")
            continue

        url = record["url"]
        if url not in downloaded:
            with urlopen(url, timeout=30) as response:
                downloaded[url] = response.read()
        content = downloaded[url]
        if hashlib.sha256(content).hexdigest() != expected:
            raise ValueError(f"The published source has changed: {url}")
        path.write_bytes(content)
        print(f"Downloaded {record['path']}")


if __name__ == "__main__":
    main()
