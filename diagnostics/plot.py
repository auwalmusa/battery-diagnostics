"""Plot the measured channels and label them at the first Cell 1 minimum."""

from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
from matplotlib import font_manager
import matplotlib.pyplot as plt

NAVY = "#04206F"
SLATE = "#405776"
TEAL = "#007768"
ORANGE = "#C44C12"
FONT_DIR = Path(__file__).resolve().parents[1] / "assets" / "fonts"


def render(rows, target):
    """Plot the original five-second readings with a shared time axis."""
    for font in FONT_DIR.glob("*.ttf"):
        font_manager.fontManager.addfont(font)
    with plt.rc_context({"font.family": "DM Sans", "path.simplify": False}):
        _draw(rows, target)


def _draw(rows, target):
    dates = [datetime.fromisoformat(r["timestamp"]) for r in rows]
    hours = [(stamp - dates[0]).total_seconds() / 3600 for stamp in dates]
    i = min(range(len(rows)), key=lambda j: rows[j]["cell_1_mV"])
    event = rows[i]
    fig, axes = plt.subplots(2, 1, figsize=(11, 6.65), sharex=True)
    fig.subplots_adjust(left=.075, right=.775, top=.879, bottom=.155, hspace=.50)
    settings = [
        ("Cell voltages", "cell_1_mV", "peer_median_mV", "Cell 1", "Peer median",
         [0, 1, 2, 3], (0, 3.8)),
        ("Pack and cell sum", "cell_sum_mV", "pack_mV", "Cell sum", "Pack",
         [24, 25, 26, 27], (23.55, 27.22)),
    ]
    for ax, (title, a, b, label, reference, ticks, limits) in zip(axes, settings):
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#D2DCEC", linewidth=.85)
        ax.set(xlim=(0, 24), ylim=limits, yticks=ticks)
        ax.set_ylabel("V", rotation=0, labelpad=13, color=SLATE, fontsize=13)
        ax.spines[:].set_visible(False)
        ax.spines["bottom"].set_visible(True)
        ax.spines["bottom"].set_color("#C3CEE1")
        ax.tick_params(length=0, colors=SLATE, labelsize=13, pad=8)
        ax.text(0, 1.10, title, color=NAVY, weight="bold", size=17,
                transform=ax.transAxes)
        ax.axvline(hours[i], color=SLATE, lw=1, linestyle=(0, (3, 3)))
        ax.text(hours[i], 1.10, dates[i].strftime("%H:%M:%S"), color=NAVY,
                size=13, ha="center", weight="bold", transform=ax.get_xaxis_transform())
        ax.text(1.047, 1.10, "At the marker", color=SLATE, size=13,
                transform=ax.transAxes)
        for key, name, colour, shape in [(a, label, ORANGE, "o"),
                                         (b, reference, TEAL, "s")]:
            value = event[key] / 1000
            ax.plot(hours, [r[key] / 1000 for r in rows], color=colour, lw=1.8)
            ax.scatter(hours[i], value, s=80, marker=shape, color=colour,
                       edgecolor="white", zorder=4)
            for string, offset, size in [(name, 6, 14), (f"{value:.3f} V", -13, 17)]:
                ax.annotate(string, (1.047, value), xycoords=ax.get_yaxis_transform(),
                            xytext=(0, offset), textcoords="offset points", va="center",
                            annotation_clip=False, color=colour, weight="bold", size=size)
    axes[1].set_xticks([0, 6, 12, 18, 24],
                       ["12:00", "18:00", "00:00", "06:00", "12:00"])
    fig.text(.075, .042, "12 Aug 2018", fontsize=12, color=SLATE)
    fig.text(.425, .042, "Logged time, 5 s intervals", ha="center", size=12, color=SLATE)
    fig.text(.775, .042, "13 Aug 2018", ha="right", fontsize=12, color=SLATE)
    fig.savefig(target, dpi=160, facecolor="white")
    plt.close(fig)
