"""Draw the first positive lobes of S2/phi for each array. Requires matplotlib."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

def first_lobe(radius, spacing, neighbors):
    q = abs(radius - spacing)
    if q >= 2:
        return 0.0
    # The factored integral avoids subtraction at the shell endpoints.
    tail = (2 - q)**3 * (q*q + 6*q + 4) / 80
    return neighbors * tail / (2 * spacing * radius)

def draw():
    plt.rcParams.update({"font.size": 11, "svg.fonttype": "none",
                         "svg.hashsalt": "pore-dimer-first-peak"})
    fig, axes = plt.subplots(1, 2, sharey=True, figsize=(8.6, 3.55))
    for ax, spacing, neighbors, title, color in zip(
        axes, (5, 50), (1, 12), ("Paired pores", "Face-centered cubic"),
        ("#12645a", "#8f461b")
    ):
        radii = [spacing - 2 + 4*i/600 for i in range(601)]
        values = [first_lobe(r, spacing, neighbors) for r in radii]
        ax.fill_between(radii, values, color=color, alpha=0.13)
        ax.plot(radii, values, lw=2.5, color=color)
        ax.set(xlim=(spacing-2, spacing+2), ylim=(0, 0.0099),
               xticks=range(spacing-2, spacing+3))
        ax.set_title(title, fontsize=14, loc="left", weight="bold")
        ax.axvline(spacing, linewidth=0.7, linestyle=":", color="#64716d")
        ax.text(spacing, max(values)+0.00035, f"{100*max(values):.4f}%",
                ha="center", color=color, weight="bold")
        ax.set_xlabel("Separation in pore radii")
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=1))
        ax.grid(axis="y", lw=0.65, color="#d7dbd8")
        ax.set_axisbelow(True)
        ax.spines[["top","right"]].set_visible(False)
    axes[0].set_ylabel("Conditional pore probability  $S_2/\\phi$")
    fig.subplots_adjust(left=0.12, right=0.98, bottom=0.19, top=0.85, wspace=0.16)
    fig.savefig(Path(__file__).with_name("first-peaks.svg"), metadata={"Date": None})
    plt.close(fig)

if __name__ == "__main__":
    draw()
