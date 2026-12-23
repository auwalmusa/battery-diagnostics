"""Cell-to-pack voltage consistency checks for eight series cells."""

import csv
import gzip
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path
from statistics import median

CELLS = [f"U_Cell_{i}" for i in range(1, 9)]
FIELDS = ["Timestamp", "U_Battery", "I_Battery", *CELLS]
START = datetime(2018, 8, 12, 12)
END = START + timedelta(days=1)
STEP = timedelta(seconds=5)
WINDOW_SIZE = (END - START) // STEP + 1
BASELINE_SIZE = timedelta(hours=4) // STEP


def window(reader):
    """Select the inclusive case window, checking the original log cadence."""
    if not reader.fieldnames or not set(FIELDS).issubset(reader.fieldnames):
        raise ValueError(f"Expected columns: {FIELDS}")
    expected = START
    for row in reader:
        stamp = row["Timestamp"]
        if not stamp:
            raise ValueError("Missing timestamp")
        if not str(START) <= stamp <= str(END):
            continue
        if stamp != str(expected):
            raise ValueError(f"Expected {expected}, found {stamp}. Check gaps and duplicates.")
        yield {key: row[key] for key in FIELDS}
        expected += STEP
    if expected != END + STEP:
        raise ValueError(f"Incomplete case window. Next expected timestamp: {expected}")


def millivolts(value):
    """Require the source resolution. Never replace a missing signal with zero."""
    voltage = Decimal(value) * 1000
    if not voltage.is_finite() or voltage != voltage.to_integral_value():
        raise ValueError(f"Invalid millivolt value: {value}")
    return int(voltage)


def check(row):
    """Return signed residual, peer median and conditional Cell 1 estimate."""
    try:
        pack = millivolts(row["U_Battery"])
        v = [millivolts(row[name]) for name in CELLS]
        current = float(row["I_Battery"])
        if not abs(current) < float("inf"):
            raise ValueError("Non-finite current")
    except (ArithmeticError, TypeError, KeyError, ValueError) as exc:
        raise ValueError(f"Invalid measurement at {row.get('Timestamp')}") from exc
    return {
        "timestamp": row["Timestamp"],
        "current_A": current,
        "cell_1_mV": v[0],
        "peer_median_mV": median(v[1:]),
        "pack_mV": pack,
        "cell_sum_mV": sum(v),
        "residual_mV": pack - sum(v),
        "implied_cell_1_mV": pack - sum(v[1:]),
    }


def analyse(path):
    """Stream the source file and hold only the selected day in memory."""
    path = Path(path)
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="", encoding="utf-8-sig") as source:
        rows = [check(row) for row in window(csv.DictReader(source))]
    # min returns the first occurrence when readings tie.
    event = min(rows, key=lambda r: r["cell_1_mV"])
    baseline = median(abs(r["residual_mV"]) for r in rows[:BASELINE_SIZE])
    summary = {
        "samples": len(rows),
        "baseline_samples": BASELINE_SIZE,
        "baseline_median_abs_residual_mV": baseline,
        "first_minimum": event,
    }
    return rows, summary
