"""Independent recount of the Pixel Flow tables (audit before publishing).

Does not import parse_pf.py and does not use its ad vocabulary. It classifies
frames only by the game's own screens (and iOS overlays); every run of 2+ frames
that is none of those, between two pieces of gameplay, is an interruption
("gap method"). Each ads.csv row must be explained by this listing and vice versa.

Usage: python3 -I analysis/audit_recount.py  (from the study folder)
Writes data/audit_recount.txt and data/ads_audit.csv. E-mail addresses are redacted.
"""
import csv
import json
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OCR = ROOT / "data" / "ocr"
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
# up to two junk characters before the header: 1 Dec L63 at 577 s read "(o Level 63" (icon left of the text)
HEADER = re.compile(r"^(?:\S{1,2}\s)?Le?ve?l\s*(\d{1,3})$", re.I)
DIGITS = re.compile(r"^\D?(\d{2,5})$")
# iOS overlays seen in the recordings (alerts, Control Center, home screen)
SYSTEM = re.compile(r"Battery|Low Power Mode|Do Not|Game Overlay|Turkcell|Duolingo|TikTak|"
                    r"Ismarl|iPhone will power off", re.I)
# the game's own non-level screens: live-ops, shop, leaderboard, feature intros, tutorial
GAMEUI = re.compile(r"Pixel Pass|Pixel Race|Fairy Forest|Leaderboard|Change Your|Are You Sure|"
                    r"Remove all|intrusive ads|BUNDLES|Bundle|New Feature|unlocked!|Congratulations|"
                    r"Out of Shots|piggy|remaining|Beat \d+ levels|amazing rewards|Start Rewards|"
                    r"\bloom\b|Overtake|"
                    # 1 Dec 01:02 recording: Cosmic Journey event map, Teams menu, Settings (Sounds, Haptic)
                    r"Cosmic Journey|Type team name|Haptic|"
                    # 29 Nov 19:09 recording t=1051: Pixel Arena intro after the L31 win (checked on the frame)
                    r"Keep winning levels|"
                    # 1 Dec 01:16-13:06 recordings: Fire Quest (after L70), Christmas Pass page (L81-90),
                    # Medal Rush intro (after L81)
                    r"Fire Quest|Christmas Pass|Medal Rush", re.I)
PLAYING = ("GAME", "PLAY")


def red(s):
    return EMAIL.sub("[email]", s)


def classify(lines):
    """Return (screen, level, coins) for one frame using the game's own screens only."""
    text = " | ".join(l["s"] for l in lines)
    low = text.lower()
    level = coins = None
    for l in lines:
        m = HEADER.match(l["s"].strip())
        if m and 0.3 < l["x"] < 0.7 and l["y"] < 0.12:
            level = int(m.group(1))
        d = DIGITS.match(l["s"].strip().replace(",", ""))
        if d and l["x"] > 0.6 and l["y"] < 0.12 and coins is None:
            coins = int(d.group(1))
    # slot counter "n/5"; some levels have more slots (1 Dec L63: "4/6")
    slots = any(re.fullmatch(r"\d/[5-9]", l["s"].strip()) and l["x"] < 0.2 for l in lines)
    # Apple purchase sheet only; an advertised app's App Store page says "In-App Purchases"
    if ("one-time charge" in low or "double click" in low or "to pay" in low
            or "purchase has been" in low
            or any(l["s"].strip().lower() == "in-app purchase" for l in lines)):
        return "PAY", level, coins
    if "out of space" in low or "clear conveyor" in low:
        return "OOS", level, coins
    if "you failed" in low or "try again" in low:
        return "FAILED", level, coins
    # win card; when Continue is tapped fast the card shares its only frame with Loading
    if "completed" in low or (any(l["s"].strip() == "REWARDS" for l in lines)
                              and "continue" in low and "congratulations" not in low):
        return "WIN", level, coins
    if "enjoying pixel flow" in low:
        return "RATING", level, coins
    if SYSTEM.search(text):
        return "SYSTEM", level, coins
    if GAMEUI.search(text):
        return "GAMEUI", level, coins
    if level is not None and (slots or coins is not None):
        return "GAME", level, coins
    if slots:
        return "PLAY", level, coins  # gameplay with an unreadable header
    # Vision sometimes reads a gameplay frame upside down (1 Dec 12:26 rec, L91-95: "3/5" -> "S/E", "760" -> "09L");
    # an odd token at the slot-counter position then marks gameplay. Checked 2 Dec: all 56 such frames that would
    # otherwise be OTHER were gameplay, none was an ad.
    if any(re.fullmatch(r"\S/\S", l["s"].strip()) and l["x"] < 0.2 and 0.58 < l["y"] < 0.70 for l in lines):
        return "PLAY", level, coins
    if any(l["s"].strip() in ("Start", "START") and l["y"] > 0.94 for l in lines):
        return "HOME", level, coins
    if "loading" in low or any(l["s"].strip().upper() == "FLOW" and 0.3 < l["y"] < 0.45 for l in lines):
        return "LOADING", level, coins
    if not lines:
        return "BLANK", level, coins
    return "OTHER", level, coins


def runs(seq):
    """Compress [(t, screen, ...)] into runs of the same screen: [screen, t0, t1, n]."""
    out = []
    for t, s, *_ in seq:
        if out and out[-1][0] == s and t - out[-1][2] <= 1:
            out[-1][2] = t
            out[-1][3] += 1
        else:
            out.append([s, t, t, 1])
    return out


def main():
    ads_csv = list(csv.DictReader(open(ROOT / "data" / "ads.csv")))
    out = []
    p = out.append
    ads = []    # interruptions found by the gap method
    wins = []   # (rec, t_win, level)
    fails = []  # (rec, t_failed_screen, level)
    for f in sorted(OCR.glob("*.jsonl")):
        rec = f.stem
        frames = [json.loads(x) for x in open(f)]
        seq = []
        last_level = None
        for fr in frames:
            s, lv, co = classify(fr["lines"])
            # header-like text inside ads ("Level 1" in a word-game ad) is not our level
            if s == "GAME" and last_level is not None and not (last_level <= lv <= last_level + 1):
                s = "OTHER"
            if s == "GAME":
                last_level = lv
            seq.append((fr["t"], s, lv, co, fr["lines"]))
        p(f"\n=== {rec}: {len(frames)} frames, t {frames[0]['t']}-{frames[-1]['t']}")
        stretch, level = [], None
        for item in seq + [(10**9, "END", None, None, [])]:
            if item[1] not in PLAYING and item[1] != "END":
                stretch.append(item)
                continue
            if stretch:
                rr = runs(stretch)
                p(f"  L{level} [{stretch[0][0]}-{stretch[-1][0]}] " +
                  " > ".join(f"{s}x{n}@{t0}" for s, t0, t1, n in rr))
                for s, t0, t1, n in rr:
                    if s == "WIN":
                        wins.append((rec, t0, level))
                    if s == "FAILED":
                        fails.append((rec, t0, level))
                # interruptions: OTHER runs, bridged across BLANK frames and 1-2 frame gaps
                cand = []
                for s, t0, t1, n in rr:
                    if s == "OTHER" or (s == "BLANK" and cand and t0 - cand[-1][1] <= 1):
                        if cand and t0 - cand[-1][1] <= 3:
                            cand[-1][1] = t1
                        else:
                            cand.append([t0, t1])
                for t0, t1 in cand:
                    if t1 - t0 + 1 < 2:
                        continue
                    prior = [r[0] for r in rr if r[2] < t0 and r[0] in ("WIN", "FAILED", "OOS", "PAY")]
                    ctx = {"WIN": "after_win"}.get(prior[-1], "after_fail") if prior else "other"
                    texts = list(dict.fromkeys(red(l["s"]) for t, s, lv, co, ls in stretch
                                               if t0 <= t <= t1 and s == "OTHER" for l in ls))
                    ads.append({"recording": rec, "t": t0, "end": t1, "seconds": t1 - t0 + 1,
                                "level": level, "context": ctx, "text": " | ".join(texts[:6])[:110]})
                stretch = []
            if item[1] == "GAME":
                level = item[2]
    # compare with ads.csv
    p("\n=== Interruptions found by the gap method vs ads.csv")
    used = set()
    for a in ads:
        hit = [i for i, c in enumerate(ads_csv) if c["recording"] == a["recording"]
               and int(c["t"]) <= a["end"] + 1 and int(c["t"]) + int(c["seconds"]) >= a["t"] - 1]
        used.update(hit)
        a["in_ads_csv"] = bool(hit)
        tag = ("= ads.csv " + ",".join(f"{ads_csv[i]['t']}/{ads_csv[i]['seconds']}s" for i in hit)) if hit else "NEW"
        p(f"  {a['recording'][16:30]} t={a['t']:>4} {a['seconds']:>2}s L{a['level']} {a['context']:<10} {tag:<20} :: {a['text']}")
    p("\n=== ads.csv rows not found by the gap method")
    for i, c in enumerate(ads_csv):
        if i not in used:
            p(f"  {c['recording'][16:30]} t={c['t']} {c['seconds']}s L{c['level']} :: {red(c['first_text'])[:100]}")
    # summary
    secs = [a["seconds"] for a in ads]
    p(f"\n=== Summary: {len(ads)} interruptions, {sum(secs)} s, median {statistics.median(secs)} s, "
      f"after a win {sum(a['context'] == 'after_win' for a in ads)}, "
      f"after a fail {sum(a['context'] == 'after_fail' for a in ads)}, other {sum(a['context'] == 'other' for a in ads)}")
    # gaps between consecutive interruptions in the same recording
    gaps = []
    for a, b in zip(ads, ads[1:]):
        if a["recording"] == b["recording"]:
            gaps.append((b["t"] - a["end"], a["recording"][16:30], a["t"], b["t"]))
    p(f"\n=== Shortest gaps between interruptions (start minus previous end): "
      + ", ".join(f"{g}s ({r} {x}->{y})" for g, r, x, y in sorted(gaps)[:6]))
    # fails (You Failed / Try Again) from level 19: ad after?
    p("\n=== Fails from level 19: ad after? seconds since previous ad ended")
    for rec, tf, lv in fails:
        if lv is None or lv < 19:
            continue
        nxt = [a for a in ads if a["recording"] == rec and a["context"] == "after_fail" and 0 <= a["t"] - tf <= 20]
        prev = [a for a in ads if a["recording"] == rec and a["end"] < tf]
        since = (tf - prev[-1]["end"], "") if prev else (tf, "*")
        p(f"  L{lv:<3} {rec[16:30]} fail@{tf:<5} ad_after={'yes' if nxt else 'no ':<4} since_prev_ad={since[0]}{since[1]}")
    # wins and whether an ad followed, with seconds since the previous ad ended (or recording start)
    p("\n=== Wins from level 19: ad after? seconds since previous ad ended (or since recording start: *)")
    for rec, tw, lv in wins:
        if lv is None or lv < 19:
            continue
        # 25 s: the Fire Quest prize page can sit between the win card and the ad (1 Dec 11:10 rec, L87: 20 s)
        nxt = [a for a in ads if a["recording"] == rec and a["context"] == "after_win" and 0 <= a["t"] - tw <= 25]
        prev = [a for a in ads if a["recording"] == rec and a["end"] < tw]
        since = (tw - prev[-1]["end"], "") if prev else (tw, "*")
        p(f"  L{lv:<3} {rec[16:30]} win@{tw:<5} ad_after={'yes' if nxt else 'no ':<4} since_prev_ad={since[0]}{since[1]}")
    with open(ROOT / "data" / "ads_audit.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["recording", "t", "end", "seconds", "level", "context", "in_ads_csv", "text"])
        w.writeheader()
        w.writerows(ads)
    (ROOT / "data" / "audit_recount.txt").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
