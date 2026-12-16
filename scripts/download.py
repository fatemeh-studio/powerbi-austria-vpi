"""Download raw data files into data/raw/.

Edit SOURCES for each project.
Run from the repo root:
    python scripts/download.py            # skip files that already exist
    python scripts/download.py --force    # download everything again
"""

from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"

# filename -> URL (fill in per project)
SOURCES: dict[str, str] = {
    # "example.csv": "https://example.org/data.csv",
}


def download(name: str, url: str, force: bool = False) -> None:
    target = RAW_DIR / name
    if target.exists() and not force:
        print(f"skip  {name} (exists)")
        return
    print(f"get   {name} <- {url}")
    tmp = target.with_suffix(target.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as resp, tmp.open("wb") as f:
        while chunk := resp.read(1 << 20):
            f.write(chunk)
    tmp.replace(target)
    print(f"done  {name} ({target.stat().st_size / 1e6:.1f} MB)")


def main() -> None:
    if not SOURCES:
        sys.exit("SOURCES is empty: add filename -> URL pairs first.")
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    force = "--force" in sys.argv
    for name, url in SOURCES.items():
        download(name, url, force)


if __name__ == "__main__":
    main()