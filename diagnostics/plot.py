"""Render both comparisons on the same time axis from the checked rows."""

from datetime import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK = "#102a45"
MUTED = "#466078"
BLUE = "#1064be"
ORANGE = "#bc4818"


def render(rows, target):
    start = datetime.fromisoformat(rows[0]["timestamp"])
    hours = [(datetime.fromisoformat(r["timestamp"]) - start).total_seconds() / 3600
             for r in rows]
    i = min(range(len(rows)), key=lambda n: rows[n]["cell_1_mV"])
    event = rows[i]
    x = hours[i]
    fig, axes = plt.subplots(2, 1, figsize=(10.8, 5.9), sharex=True)
    fig.subplots_adjust(left=.074, right=.96, top=.885, bottom=.164, hspace=.545)
    settings = [
        ("cell_1_mV", "peer_median_mV", "Cell 1", "Median of cells 2 to 8",
         [0, 1, 2, 3], (-.1, 3.8)),
        ("cell_sum_mV", "pack_mV", "Sum of eight cells", "Pack voltage",
         [24, 25, 26, 27], (23.66, 27.24)),
    ]
    for ax, (a, b, label, reference, ticks, limits) in zip(axes, settings):
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#dfe8f0", linewidth=.85)
        ax.set(xlim=(0, 24), ylim=limits, yticks=ticks)
        ax.set_ylabel("V", rotation=0, labelpad=14, color=MUTED, fontsize=12)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, colors=MUTED, labelsize=11, pad=7)
        ax.axvline(x, color="#8397ad", linewidth=1, linestyle=(0, (3, 3)))
        for key, name, col in [(a, label, ORANGE), (b, reference, BLUE)]:
            ax.plot(hours, [r[key] / 1000 for r in rows], color=col, label=name, lw=1.8)
            ax.scatter(x, event[key] / 1000, s=56, color=col, edgecolor="white", zorder=4)
        ax.legend(loc="lower left", bbox_to_anchor=(-.01, 1.015), ncol=2,
                  frameon=False, fontsize=12, borderaxespad=0, labelcolor=INK)
    axes[0].annotate(f'{event["cell_1_mV"]/1000:.3f} V',
                     xy=(x, event["cell_1_mV"]/1000), xytext=(x+1.5, 1.65),
                     color=ORANGE, fontsize=14, weight="bold",
                     arrowprops=dict(arrowstyle="-", color=ORANGE, shrinkB=6))
    lo, hi = event["cell_sum_mV"]/1000, event["pack_mV"]/1000
    axes[1].annotate("", (x+.45, hi), (x+.45, lo),
                     arrowprops=dict(arrowstyle="|-|", color=INK, lw=1.25))
    axes[1].text(x+.8, (lo+hi)/2, f'{hi-lo:.3f} V gap', va="center", color=INK,
                 weight="bold", fontsize=14)
    axes[1].set_xticks([0, 6, 12, 18, 24],
                       ["12:00", "18:00", "00:00", "06:00", "12:00"])
    fig.text(.074, .038, "12 Aug 2018", fontsize=11, color=MUTED)
    fig.text(.515, .038, "System 14   /   Logged time   /   5 s intervals",
             ha="center", fontsize=11, color=MUTED)
    fig.text(.96, .038, "13 Aug 2018", ha="right", fontsize=11, color=MUTED)
    fig.savefig(target, dpi=160, facecolor="white")
    plt.close(fig)
