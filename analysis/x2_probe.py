#!/usr/bin/env python3
"""Check every win screen for the rewarded "80 x2" button by colour, because OCR rarely reads that button.

Usage: python3 -I analysis/x2_probe.py <probe binary>     (built from analysis/probe.swift; writes data/x2.csv)

Calibrated on 1 Dec 2026 against six frames checked by eye: at x=0.80, y=0.672 the button is gold (~195,160,77);
without it the card shows through (blue ~42,155,254; purple and red cards fail the green test). A win counts as
"x2 shown" when any probe inside its win screen (every 0.3 s, from 0.6 s before its first OCR frame) is gold.
"""
import csv
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from parse_pf import frame_info  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
binary = sys.argv[1]
att = list(csv.DictReader(open(ROOT / "data" / "attempts.csv", encoding="utf-8")))
rows = []
for p in sorted((ROOT / "data" / "ocr").glob("*.jsonl")):
    frames = [frame_info(json.loads(l)) for l in open(p, encoding="utf-8")]
    eps, i = [], 0
    while i < len(frames):
        if frames[i]["screen"] == "complete":
            j = i
            while j < len(frames) and frames[j]["screen"] == "complete":
                j += 1
            eps.append((frames[i]["t"], frames[j - 1]["t"]))
            i = j
        else:
            i += 1
    if not eps:
        continue
    # 1-fps OCR can catch a win screen late, so probe from 0.6 s before its first OCR frame (levels 40, 45, 49 and 57
    # showed the button at -0.6 s while the first OCR frame was already fading into the loading screen)
    times = [(a, a + k * 0.3) for a, b in eps for k in range(-2, int((b - a) / 0.3) + 3)]
    # the recordings are not published; never probe a missing file silently
    video = next((d / (p.stem + ".mp4") for d in (ROOT / "recordings",)
                  if (d / (p.stem + ".mp4")).exists()), None)
    if video is None:
        print("VIDEO NOT FOUND, win screens not probed:", p.stem)
        continue
    out = subprocess.run([binary, "0.80", "0.672", "0.008"] + [f"{video}::{t:.2f}" for _, t in times],
                         capture_output=True, text=True).stdout.split("\n")
    gold = {}
    for (a, _), line in zip(times, out):
        parts = line.split()
        if len(parts) == 4:
            r, g, b = map(int, parts[1:])
            gold[a] = gold.get(a, False) or (r > 150 and g > 120 and b < 130)
    for a in sorted(gold):
        lv = next((x["level"] for x in att if x["recording"] == p.stem and x["result"] == "win" and float(x["end_t"]) == a), "")
        rows.append({"recording": p.stem, "t": a, "level": lv, "x2_shown": gold[a]})
with open(ROOT / "data" / "x2.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["recording", "t", "level", "x2_shown"])
    w.writeheader()
    w.writerows(rows)
print(len(rows), "win screens;", sum(r["x2_shown"] for r in rows), "with the x2 button")
print(" ".join(f"{r['level']}:{'x2' if r['x2_shown'] else '-'}" for r in sorted(rows, key=lambda r: int(r['level'] or 0))))
