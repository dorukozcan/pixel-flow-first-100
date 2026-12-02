#!/usr/bin/env python3
"""Draw the README figure from the tables: what happened at each of levels 1 to 100.

Run:  python3 analysis/make_figure.py     (needs matplotlib; writes figures/first_100_levels.png)
"""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from matplotlib.transforms import blended_transform_factory  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SURFACE, INK, INK2, MUTED, GRID, AXIS, WASH = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#f0efec"
ADS, SPEND = "#2a78d6", "#eb6834"          # categorical slots 1 and 2 of the series' validated palette
plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"], "font.size": 9.5})


def rows(name):
    with open(ROOT / "data" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def n(x):
    return int(x) if x not in ("", None) else None


att, off, lev = (rows(f) for f in ("attempts.csv", "offers.csv", "levels.csv"))
wins = [a for a in att if a["result"] == "win"]
x2_yes = [n(a["level"]) for a in wins if a["x2_shown"] == "True"]
x2_checked = [n(a["level"]) for a in wins if a["x2_shown"] in ("True", "False") and n(a["level"]) >= 10]
x2_unknown = [n(a["level"]) for a in wins if n(a["level"]) >= 10 and a["x2_shown"] == ""]
ad_yes = [n(a["level"]) for a in wins if a["ad_after"] == "yes"]
ad_unknown = [n(a["level"]) for a in wins if n(a["level"]) >= 19 and a["ad_after"] == ""]
tray = [(n(a["level"]), a["result"]) for a in att if n(a["add_tray_bought"])]
label = {n(x["level"]): x["label"] for x in lev if x["label"]}

LANES = [  # y, name, key figure
    (4, "Rewarded x2 on the win screen", f"{sum(lv in x2_yes for lv in x2_checked)} of {len(x2_checked)} checked from level 10; never pressed"),
    (3, "Full-screen ad after the win", f"after {len(ad_yes)} of {sum(a['ad_after'] in ('yes', 'no') for a in wins if n(a['level']) >= 19)} "
                                        "wins from level 19 (gray = unknown)"),
    (2, "Add Tray bought (300 coins)", f"{len(tray)} attempts, {sum(r == 'win' for _, r in tray)} won"),
    (1, "Out of space: 900-coin continue", f"{len(off)} offers: {sum(o['decision'] == 'bought' for o in off)} bought, "
                                           f"{sum(o['decision'] == 'declined' for o in off)} declined "
                                           f"({sum(n(o['short_by']) > 0 for o in off)} short of coins)"),
    (0, "Difficulty label", "tall: Very Hard and Ultra Hard, short: Hard"),
]
H = 0.56                                   # mark height inside a lane

fig = plt.figure(figsize=(10, 4.3), dpi=200, facecolor=SURFACE)
ax = fig.add_axes([0.285, 0.235, 0.695, 0.58], facecolor=SURFACE)
ax.axvspan(0.5, 18.5, ymin=0.55, ymax=0.8, color=WASH, zorder=0, lw=0)
ax.text(9.5, 3, "No ads before the\nlevel 19 win", ha="center", va="center", fontsize=8.6, color=INK2, zorder=1)
for x in range(10, 101, 10):
    ax.axvline(x, color=GRID, lw=0.6, zorder=0)


def bars(y, levels, color, height=lambda lv: 1.0):
    for lv in levels:
        ax.add_patch(Rectangle((lv - 0.36, y - H / 2), 0.72, H * height(lv), facecolor=color, edgecolor="none", zorder=2))


bars(4, x2_yes, ADS)
bars(4, x2_unknown, AXIS)
bars(3, ad_yes, ADS)
bars(3, ad_unknown, AXIS)
bars(0, sorted(label), MUTED, height=lambda lv: 1.0 if label[lv] in ("Very Hard", "Ultra Hard") else 0.5)

# offers: one marker per offer, stacked when a level had several; filled = bought, hollow = declined
per = defaultdict(list)
for o in off:
    per[n(o["level"])].append(o)
for lv, group in per.items():
    for k, o in enumerate(group):
        y = 1 + (k - (len(group) - 1) / 2) * 0.17
        bought = o["decision"] == "bought"
        ax.scatter([lv], [y], s=34, marker="o", facecolor=SPEND if bought else SURFACE,
                   edgecolor=SURFACE if bought else SPEND, linewidth=1.0 if bought else 1.4, zorder=3,
                   alpha=0.4 if o["source"] == "notes" else 1.0)
seen = defaultdict(int)
for lv, result in tray:
    y = 2 + (seen[lv] - 0.5 * (sum(1 for x, _ in tray if x == lv) - 1)) * 0.2
    seen[lv] += 1
    ax.scatter([lv], [y], s=40, marker="^", facecolor=SPEND if result == "win" else SURFACE,
               edgecolor=SURFACE if result == "win" else SPEND, linewidth=1.0 if result == "win" else 1.4, zorder=3)

tr = blended_transform_factory(ax.transAxes, ax.transData)
for y, name, stat in LANES:
    ax.text(-0.025, y + 0.04, name, transform=tr, ha="right", va="bottom", fontsize=10, color=INK)
    ax.text(-0.025, y - 0.02, stat, transform=tr, ha="right", va="top", fontsize=8.2, color=INK2)

ax.set_xlim(0.5, 100.5)
ax.set_ylim(-0.55, 4.5)
ax.set_xticks([1] + list(range(10, 101, 10)))
ax.tick_params(axis="x", colors=MUTED, labelsize=8.6, length=0, pad=4)
ax.set_yticks([])
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color(AXIS)
ax.spines["bottom"].set_linewidth(0.8)
ax.set_xlabel("Level", color=INK2, fontsize=9, labelpad=4)

fig.text(0.02, 0.955, "Pixel Flow, levels 1 to 100: continue offers, Add Tray and ads",
         fontsize=13, color=INK, weight="bold", va="top")
fig.text(0.02, 0.895, "One new player, iPhone, Türkiye App Store, 27 November to 1 December 2026, no money spent. "
         "Played with screen recording on, read at one frame per second.", fontsize=9.2, color=INK2, va="top")

handles = [Line2D([], [], ls="none", marker="o", ms=6, mfc=SPEND, mec=SURFACE, label="continue bought"),
           Line2D([], [], ls="none", marker="o", ms=6, mfc=SURFACE, mec=SPEND, mew=1.4, label="declined: attempt lost"),
           Line2D([], [], ls="none", marker="^", ms=6.5, mfc=SPEND, mec=SURFACE, label="Add Tray, won"),
           Line2D([], [], ls="none", marker="^", ms=6.5, mfc=SURFACE, mec=SPEND, mew=1.4, label="Add Tray, lost"),
           Line2D([], [], ls="none", marker="o", ms=6, mfc=SPEND, mec=SURFACE, alpha=0.4, label="pale: from my play notes"),
           Line2D([], [], ls="none", marker="s", ms=5.8, mfc=AXIS, mec=AXIS, label="gray = unknown")]
fig.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.02, 0.068), ncol=6, frameon=False, fontsize=8.2,
           labelcolor=INK2, handletextpad=0.3, columnspacing=1.2, borderaxespad=0)
fig.text(0.02, 0.022, f"{len(att)} attempts: {len(wins)} wins and {len(att) - len(wins)} losses. Every logged loss followed an "
         "out-of-space offer. Stacked markers: several offers or purchases on one level.", fontsize=7.8, color=MUTED, va="bottom")

out = ROOT / "figures" / "first_100_levels.png"
out.parent.mkdir(exist_ok=True)
fig.savefig(out, facecolor=SURFACE)
print(f"wrote {out.relative_to(ROOT)}")
