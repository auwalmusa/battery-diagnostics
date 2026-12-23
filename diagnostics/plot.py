"""Render the System 14 field record using the Battery Diagnostics palette."""

from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
from matplotlib import font_manager
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator

NAVY = "#04206F"
BLUE = "#1257D6"
ORANGE = "#D9480F"
SLATE = "#4A5A86"
GRID = "#DCE3F0"
FONT_DIR = Path(__file__).resolve().parents[1] / "assets" / "fonts"


def render(rows, target):
    """Retain all samples, including short transients around midnight."""
    for font in FONT_DIR.glob("*.ttf"):
        font_manager.fontManager.addfont(font)
    with plt.rc_context({"font.family": "DM Sans", "path.simplify": False,
                         "axes.facecolor": "white", "figure.facecolor": "white"}):
        _draw(rows, target)


def _draw(rows, target):
    times = [datetime.fromisoformat(row["timestamp"]) for row in rows]
    hours = [(t - times[0]).total_seconds() / 3600 for t in times]
    first = min(range(len(rows)), key=lambda i: rows[i]["cell_1_mV"])
    event = rows[first]
    x = hours[first]
    fig, axes = plt.subplots(2, 1, figsize=(10.5, 8.1), sharex=True)
    fig.subplots_adjust(left=.08, right=.94, top=.887, bottom=.124, hspace=.50)

    panels = [
        ("Cell 1 and its seven peers", "peer_median_mV", "cell_1_mV",
         "Peer median", "Cell 1", [0, 1, 2, 3], (0, 3.75)),
        ("Pack voltage and cell sum", "pack_mV", "cell_sum_mV",
         "Pack", "Sum of 8 cells", [24, 25, 26, 27], (23.65, 27.15)),
    ]
    for index, (title, ref, signal, ref_label, label, ticks, limits) in enumerate(panels):
        ax = axes[index]
        ax.set(xlim=(0, 24), ylim=limits, yticks=ticks)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=GRID, lw=.9)
        ax.spines[:].set_visible(False)
        ax.spines["bottom"].set_visible(True)
        ax.spines["bottom"].set_color(GRID)
        ax.tick_params(length=0, colors=SLATE, labelsize=13, pad=8)
        ax.text(0, 1.105, title, transform=ax.transAxes, weight="bold",
                color=NAVY, size=20)
        ax.text(1, 1.105, "Voltage (V)", transform=ax.transAxes,
                color=SLATE, size=14, ha="right")

        # Only the pack panel shows the signed pack-minus-sum discrepancy.
        top, bottom = event[ref] / 1000, event[signal] / 1000
        ax.plot([x, x], [bottom, top], lw=7 if index else 1.5,
                color="#FADCCE" if index else SLATE,
                linestyle="-" if index else (0, (2, 3)), zorder=1)
        for key, name, colour, marker, dy in [
            (ref, ref_label, BLUE, "s", -21), (signal, label, ORANGE, "o", 18)
        ]:
            y = event[key] / 1000
            ax.plot(hours, [row[key] / 1000 for row in rows], lw=2.1, color=colour)
            ax.scatter(x, y, s=105, marker=marker, color=colour,
                       edgecolor="white", linewidth=1.5, zorder=4)
            ax.annotate(f"{name}   {y:.3f} V", (x, y), xytext=(16, dy),
                        textcoords="offset points", va="center", color=colour,
                        size=14.5, weight="bold")
        if index:
            caption = f"{event['residual_mV'] / 1000:.3f} V gap"
        else:
            caption = times[first].strftime("%H:%M:%S")
        ax.annotate(caption, (x, (top + bottom) / 2), xytext=(16, 0),
                    textcoords="offset points", color=NAVY, weight="bold",
                    va="center", size=18)
    axes[1].xaxis.set_major_locator(FixedLocator([0, 6, 12, 18, 24]))
    axes[1].set_xticklabels(["12:00", "18:00", "00:00", "06:00", "12:00"])
    fig.text(.08, .026, "12 Aug 2018", color=SLATE, size=12)
    fig.text(.51, .026, "System 14   /   5 s intervals", ha="center", color=SLATE, size=12)
    fig.text(.94, .026, "13 Aug 2018", ha="right", color=SLATE, size=12)
    fig.savefig(target, dpi=180, facecolor="white")
    plt.close(fig)
