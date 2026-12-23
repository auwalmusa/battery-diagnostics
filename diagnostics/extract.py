"""Rebuild the example from the original BattGP data_sys_14.csv."""

import argparse
import csv
import gzip
import io
from pathlib import Path

from .voltage import FIELDS, window


def extract(path, target):
    # Project the original text, keeping the exact recorded precision.
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    with path.open(encoding="utf-8-sig", newline="") as src:
        writer.writerows(window(csv.DictReader(src)))
    target.parent.mkdir(exist_ok=True, parents=True)
    with target.open("wb") as raw:
        with gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as stream:
            stream.write(buf.getvalue().encode("utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--out", type=Path, default=Path("outputs/system14.csv.gz"))
    args = parser.parse_args()
    extract(args.source, args.out)
