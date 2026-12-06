#!/usr/bin/env python3
"""Compute the numbers in the README from the tables in data/ and compare each with a fixed expected value.

Run from the repository root:  python3 -I analysis/check_numbers.py
Standard library only. It does not read the README: it shows that the tables still give the reported numbers.
"""
import csv
import statistics
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def rows(name):
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


att, off, ads, lev = rows("attempts.csv"), rows("offers.csv"), rows("ads.csv"), rows("levels.csv")
n = lambda x: int(x) if x not in ("", None) else None
wins = [a for a in att if a["result"] == "win"]
losses = [a for a in att if a["result"] == "loss"]
labelled = {int(r["level"]): r["label"] for r in lev if r["label"]}

checks = []


def check(name, got, want):
    checks.append((name, got, want, got == want))


# scope
check("attempts", len(att), 115)
check("wins", len(wins), 100)
check("levels won (1-100, each once)", sorted(int(a["level"]) for a in wins), list(range(1, 101)))
check("losses", len(losses), 15)
check("losses on labelled levels", sum(int(a["level"]) in labelled for a in losses), 12)
check("Hard levels", sorted(lv for lv, x in labelled.items() if x == "Hard"), [15, 25, 35, 45, 55, 65, 75, 85, 95])
check("Very Hard levels", sorted(lv for lv, x in labelled.items() if x == "Very Hard"), [20, 30, 40, 60, 70, 80, 90])
check("Ultra Hard levels", sorted(lv for lv, x in labelled.items() if x == "Ultra Hard"), [50, 100])
check("labelled levels in all", len(labelled), 18)

# continue offers
check("offers", len(off), 22)
check("offer price always 900", {o["price"] for o in off}, {"900"})
covered = [o for o in off if n(o["short_by"]) == 0]
short = [o for o in off if n(o["short_by"]) > 0]
check("offers the balance covered", len(covered), 8)
check("covered offers bought", sum(o["decision"] == "bought" for o in covered), 7)
check("the covered offer I closed", [(o["level"], o["attempt"]) for o in covered if o["decision"] != "bought"], [("25", "1")])
check("offers short of coins", len(short), 14)
check("levels with an offer short of coins", len({o["level"] for o in short}), 9)
check("short offers bought", sum(o["decision"] == "bought" for o in short), 0)
check("coins short on level 90", [n(o["short_by"]) for o in short if o["level"] == "90"], [10, 10, 10])
check("coins short on levels 57 and 58", [(o["level"], n(o["short_by"])) for o in short if o["level"] in ("57", "58")], [("57", 60), ("58", 20)])
check("every logged loss followed an out-of-space offer (losses = declined offers)", len(losses), sum(o["decision"] == "declined" for o in off))
check("rows from the recordings / from play notes: attempts", (sum(a["source"] == "recording" for a in att), sum(a["source"] == "notes" for a in att)), (113, 2))
check("rows from the recordings / from play notes: offers", (sum(o["source"] == "recording" for o in off), sum(o["source"] == "notes" for o in off)), (21, 1))
check("continues bought on the recordings / from play notes", (sum(o["decision"] == "bought" for o in off if o["source"] == "recording"), [o["level"] for o in off if o["source"] == "notes"]), (6, ["89"]))
check("continues bought = offers bought", sum(n(a["continues_bought"]) for a in att), sum(o["decision"] == "bought" for o in off))
check("attempts with a continue all won", {a["result"] for a in att if n(a["continues_bought"])}, {"win"})

# Add Tray
tray = [a for a in att if n(a["add_tray_bought"])]
check("attempts with Add Tray", [(a["level"], a["attempt"], a["result"]) for a in tray],
      [("90", "4", "win"), ("95", "1", "loss"), ("95", "2", "win"), ("100", "2", "win")])
check("level 90 fourth attempt: 890 -> 590", [(n(a["coins_start"]), n(a["coins_end"])) for a in tray if a["level"] == "90"], [(890, 590)])
check("level 90: three losses at 890 before it", [(a["attempt"], n(a["coins_start"])) for a in losses if a["level"] == "90"],
      [("1", 890), ("2", 890), ("3", 890)])

# level 35 (README section "Level 35: what filled the slots"; its slot and counter readings come from the frames, not the tables)
l35 = [a for a in att if a["level"] == "35"]
check("level 35 attempts: result and starting balance", [(a["attempt"], a["result"], n(a["coins_start"])) for a in l35],
      [("1", "loss", 560), ("2", "loss", 560), ("3", "loss", 560), ("4", "win", 560)])
check("level 35: continues and Add Trays bought", sum(n(a["continues_bought"]) + n(a["add_tray_bought"]) for a in l35), 0)
check("level 35 offers: balance, price, coins short, decision",
      [(n(o["balance"]), o["price"], n(o["short_by"]), o["decision"]) for o in off if o["level"] == "35"], [(560, "900", 340, "declined")] * 3)

# x2 button
w10 = [a for a in wins if int(a["level"]) >= 10]
checked = [a for a in w10 if a["x2_shown"] in ("True", "False")]
check("win screens checked for x2 from level 10", len(checked), 88)
check("x2 shown on all of them", sum(a["x2_shown"] == "True" for a in checked), 88)
check("x2 never shown before level 10", sum(a["x2_shown"] == "True" for a in wins if int(a["level"]) < 10), 0)
check("x2 pressed", sum(a["x2_pressed"] == "True" for a in att), 0)

# ads
check("ads", len(ads), 90)
check("first ad after level", min(int(a["after_level"]) for a in ads), 19)
check("ads after wins / after losses", (sum(a["after"] == "win" for a in ads), sum(a["after"] == "loss" for a in ads)), (76, 14))
w19 = [a for a in wins if int(a["level"]) >= 19 and a["ad_after"] in ("yes", "no")]
check("wins from 19 whose next screen was recorded", len(w19), 79)
check("of those, followed by an ad", sum(a["ad_after"] == "yes" for a in w19), 76)
check("wins without an ad (level, seconds since the previous ad)",
      [(a["level"], a["seconds_since_previous_ad"]) for a in w19 if a["ad_after"] == "no"], [("21", "38"), ("32", "43"), ("41", "")])
l19 = [a for a in losses if int(a["level"]) >= 19 and a["ad_after"] in ("yes", "no")]
check("losses from 19 whose next screen was recorded, all followed by an ad", (len(l19), sum(a["ad_after"] == "yes" for a in l19)), (14, 14))
gaps = [int(a["seconds_since_previous_ad"]) for a in ads if a["seconds_since_previous_ad"]]
check("shortest gap between consecutive ads in the same recording (s)", min(gaps), 63)
secs = [int(a["seconds"]) for a in ads]
check("median ad length (s)", statistics.median(secs), 11)
check("ads of 80 s or more", sorted(s for s in secs if s >= 80), [87, 107, 156])

# coins
check("balance at level 1", n(att[0]["coins_start"]), 1000)
other, steps = 0, 0
for p, a in zip(att, att[1:]):
    expect = n(p["coins_start"]) - 900 * n(p["continues_bought"]) - 300 * n(p["add_tray_bought"]) + (40 if p["result"] == "win" else 0)
    if n(a["coins_start"]) != expect:
        other += n(a["coins_start"]) - expect
        steps += 1
check("balance steps that are not level rewards", (steps, other), (11, 2680))
last = att[-1]
check("level 100 win screen balance", (last["level"], last["result"], n(last["coins_end"])), ("100", "win", 140))
check("ledger: 1,000 + 40 x 100 - 900 x 7 - 300 x 4 + 2,680 = 180", 1000 + 40 * 100 - 900 * 7 - 300 * 4 + other, n(last["coins_end"]) + 40)

# scorecard (scorecard.md, Pixel Flow column)
lost_per = {}
for a in losses:
    lost_per[int(a["level"])] = lost_per.get(int(a["level"]), 0) + 1
check("B1 first level with a loss", min(lost_per), 25)
check("B2 first level with 3 or more losses", min(lv for lv, c in lost_per.items() if c >= 3), 35)
check("B3 losses per level / first-try wins, by quarter",
      [(round(sum(lost_per.get(lv, 0) for lv in range(q, q + 25)) / 25, 2), sum(lost_per.get(lv, 0) == 0 for lv in range(q, q + 25)))
       for q in (1, 26, 51, 76)], [(0.04, 24), (0.28, 21), (0.08, 23), (0.2, 22)])
tries = {}
for a in att:
    tries[int(a["level"])] = tries.get(int(a["level"]), 0) + 1
check("B4 most attempts on one level", (max(tries.values()), sorted(lv for lv, c in tries.items() if c == max(tries.values()))), (4, [35, 90]))
check("B5 levels with 5 or more attempts", sum(c >= 5 for c in tries.values()), 0)
check("C4 most offers in one attempt", max(n(a["offers"]) for a in att), 1)
check("C5 balance range on the offers", (min(n(o["balance"]) for o in off), max(n(o["balance"]) for o in off)), (360, 2010))
known = [o for o in off if o["loss_warning_screen"] in ("True", "False")]
warn = [o for o in known if o["loss_warning_screen"] == "True"]
check("C7 flows with known warning status / with a loss warning / lost after it / bought on it",
      (len(known), len(warn), sum(o["decision"] == "declined" for o in warn), [o["level"] for o in warn if o["decision"] == "bought"]),
      (21, 8, 7, ["63"]))
timed = [o for o in off if o["seconds_on_offer"]]
check("C12 median seconds on the offer: bought / declined (n)",
      (statistics.median(n(o["seconds_on_offer"]) for o in timed if o["decision"] == "bought"),
       statistics.median(n(o["seconds_on_offer"]) for o in timed if o["decision"] == "declined"),
       sum(o["decision"] == "bought" for o in timed), sum(o["decision"] == "declined" for o in timed)), (4.0, 4, 6, 15))
check("C13 short by 60 coins or less", sum(0 < n(o["short_by"]) <= 60 for o in off), 5)
income = 40 * len(wins) + other
check("D1 coin income per level: level rewards / other", (40 * len(wins) / 100, other / 100), (40.0, 26.8))
check("D2 share of income from other steps (%)", round(100 * other / income), 40)
check("D4 continues / Add Tray as a share of income (%)", (round(100 * 900 * 7 / income), round(100 * 300 * 4 / income)), (94, 18))

bad = [c for c in checks if not c[3]]
for name, got, want, ok in checks:
    if not ok:
        print(f"FAIL {name}: got {got!r}, expected {want!r}")
if bad:
    sys.exit(f"{len(bad)} of {len(checks)} data checks failed")
print(f"{len(checks)} data checks passed")
