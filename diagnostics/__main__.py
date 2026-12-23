"""Run the System 14 investigation from the project root."""

import argparse
import csv
import json
from pathlib import Path

from .voltage import analyse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("examples/system14.csv.gz"))
    parser.add_argument("--out", type=Path, default=Path("outputs"))
    parser.add_argument("--plot", action="store_true", help="Requires matplotlib")
    args = parser.parse_args()
    rows, summary = analyse(args.input)
    args.out.mkdir(exist_ok=True, parents=True)
    with (args.out / "trace.csv").open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    result = json.dumps(summary, indent=2, allow_nan=False)
    (args.out / "summary.json").write_text(result + "\n", encoding="utf-8")
    print(result)
    if args.plot:
        from .plot import render
        render(rows, args.out / "system14.png")


if __name__ == "__main__":
    main()
