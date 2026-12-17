"""Profile masthead: 42 synthetic daily observations settle into a plotted range; one exception is annotated.
Deterministic (seed 502). Writes assets/profile/masthead-{light,dark}.svg and masthead.png. Run: python3 scripts/masthead.py"""
import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"svg.fonttype": "path", "font.family": "DejaVu Sans", "svg.hashsalt": "zw"})
THEMES = {
    "light": dict(surface="#FBFAF7", ink="#1B1F24", muted="#5B636D", grid="#E4E1DA", teal="#0F766E", rust="#B4532A", neutral="#8A939C"),
    "dark": dict(surface="#1C2025", ink="#E9ECEF", muted="#A3ACB6", grid="#30363D", teal="#2DD4BF", rust="#F08A5D", neutral="#7D8792"),
}
rng = random.Random(502)
days = list(range(1, 43))
values = [100 + rng.gauss(0, 9 if d < 15 else 4) for d in days]  # noisy at first, then settles
EXC = 31
values[EXC - 1] = 70.0  # the one day that needs a person
lo, hi = 92, 108

def draw(theme, path, dpi=None):
    c = THEMES[theme]
    fig, ax = plt.subplots(figsize=(12, 3.0))
    fig.patch.set_facecolor(c["surface"]); ax.set_facecolor(c["surface"])
    ax.fill_between([14.5, 42.5], lo, hi, color=c["teal"], alpha=0.14 if theme == "light" else 0.18, lw=0)
    ax.plot(days, values, color=c["neutral"], lw=1, zorder=1)
    for d, v in zip(days, values):
        if d == EXC: continue
        inside = lo <= v <= hi
        ax.scatter([d], [v], s=16, color=c["teal"] if d >= 15 and inside else c["neutral"], zorder=2, lw=0)
    ax.scatter([EXC], [values[EXC - 1]], s=70, facecolor=c["surface"], edgecolor=c["rust"], lw=2, zorder=3)
    ax.annotate("one day outside the range:\ncheck it before reporting", xy=(EXC, values[EXC - 1]), xytext=(EXC + 2.2, 72),
                color=c["rust"], fontsize=11, va="center", arrowprops=dict(arrowstyle="-", color=c["rust"], lw=1))
    ax.text(14.6, hi + 1.2, "expected range", color=c["teal"], fontsize=10)
    ax.text(0.5, 128, "Zain Waheed", color=c["ink"], fontsize=24, fontweight="bold", va="top")
    ax.text(0.5, 119.5, "Analytics manager · consultant · educator", color=c["muted"], fontsize=12, va="top")
    ax.text(51.5, 128, "ZW", color=c["teal"], fontsize=13, fontweight="bold", ha="right", va="top")
    ax.set_xlim(0, 52); ax.set_ylim(62, 130)
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    fig.savefig(path, facecolor=c["surface"], dpi=dpi, metadata={"Date": None} if path.endswith(".svg") else None)
    plt.close(fig)

draw("light", "assets/profile/masthead-light.svg")
draw("dark", "assets/profile/masthead-dark.svg")
draw("light", "assets/profile/masthead.png", dpi=120)
print("exception day", EXC, "value", values[EXC - 1], "range", lo, hi)
