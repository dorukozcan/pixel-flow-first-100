#!/usr/bin/env python3
"""Turn the 1-fps OCR of Pixel Flow recordings into attempt, offer, ad and difficulty-label tables.

Usage: python3 -I analysis/parse_pf.py            (reads data/ocr/*.jsonl, writes data/*.csv)

Screens are recognised by their fixed English UI text, checked on video frames on 1 Dec 2026:
  gameplay    "Level N" centred at the top (y~0.07), coins top-right, slot counter "k/5" on the left (y~0.63)
  complete    "LEVEL N COMPLETED!", "REWARDS 40", "Continue" and a rewarded-video button "80 x2" (x~0.66, y~0.67)
  fail_offer  "OUT OF SPACE!", "Clear conveyor and open up slots to keep playing!", continue for "900" coins,
              an in-app card under it ("Fail Offer TRY 299.99", "Black Friday TRY 149.99"), "Hold to See the Game"
  fail_warn   "OUT OF SPACE!", "You will lose the strike in Pixel Arena!" with the x1..x10 streak bar, "900"
  failed      "You Failed", "Try Again"
  rating      iOS prompt "Enjoying Pixel Flow? Tap a star to rate it on the App Store." (not an ad)
  home        level path with "Play" (y~0.76); node numbers at x~0.5; a "Hard" / "Very Hard" pill sits ~0.06 below
              its own node (checked: level 40 is "Very Hard" on three different path positions)
  loading     "FLOW" logo and "Loading" (the game's own screen before and after ads)
Anything without game UI is an ad or another app. Ad creatives are never parsed for meaning; a playable ad can
show its own "Level 1", so a frame with an ad badge or call to action is never gameplay.
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OCR = ROOT / "data" / "ocr"
AD_MARK = re.compile(r"^(AD|Ad)$|Ads served by|Sponsored|\bINSTALL\b|Install|Learn More|Open Store|Play Now|"
                     r"Play now|(?-i:\bGET\b)|^Get( [AaАа]pp)?$|Shop Now|Kurmak|Şimdi yükle|Hemen [İI]ndirin|App Store|"
                     r"In-App Purchases|#reklam", re.I)
UI_WORDS = ("Pixel Pass", "Claim", "SETTINGS", "Settings", "Shop", "Pixel Arena", "Daily", "Collection", "NO ADS",
            "Black Friday", "Unlocked", "UNLOCKED", "Rewards", "Leaderboard", "Profile",
            # 1 Dec recordings (audit 2 Dec): the Fire Quest event page after a win was counted as an ad 4 times
            # (L71, L81, L82, L87); Christmas Pass and Medal Rush pages are game screens too
            "FIRE QUEST", "Fire Quest", "to win the challenge", "Christmas Pass", "Medal Rush")
LABEL = re.compile(r"^(Very |Super |Extreme |Ultra )?Hard$")  # audit 1 Dec: level 50 is "Ultra Hard"


def num(s):
    s = s.replace(",", "").replace(".", "").replace(" ", "").rstrip("+")
    m = re.fullmatch(r"(\d{1,6})", s)
    return int(m.group(1)) if m else None


def frame_info(r):
    ls = [l for l in r["lines"] if l["c"] > 0.35]
    text = " | ".join(l["s"] for l in ls)
    info = {"t": r["t"], "text": text}
    head = [l for l in ls if 0.3 < l["x"] < 0.7 and l["y"] < 0.12 and re.match(r"Lev?e?l\s*\d{1,3}$", l["s"].strip())]
    info["level"] = int(re.search(r"(\d{1,3})$", head[0]["s"].strip()).group(1)) if head else None
    # prefer the counter below the iOS status bar: when the status bar slides in, its battery % sits above the
    # coins (29 Nov 19:09 rec, t=1620 read "46" over "560"); the top band stays a fallback because the HUD
    # itself moves up there during some transitions (e.g. L24 t=1242 "1920" at y 0.02)
    coins = [num(l["s"]) for l in sorted((l for l in ls if l["x"] > 0.6 and l["y"] < 0.12), key=lambda l: l["y"] < 0.05)]
    info["coins"] = next((c for c in coins if c is not None and c < 100000), None)
    info["slots"] = next((l["s"] for l in ls if re.fullmatch(r"\d/5", l["s"].strip()) and l["x"] < 0.35), None)
    info["ad_mark"] = any(AD_MARK.search(l["s"].strip()) for l in ls)
    info["bottom_ad"] = any(AD_MARK.search(l["s"].strip()) for l in ls if l["y"] > 0.88)
    has = lambda s: s in text
    if has("OUT OF SPACE") or has("open up slots to keep") or has("Hold to See the Game"):
        info["screen"] = "fail_warn" if (has("You will lose") or has("Pixel Arena")) else "fail_offer"
        info["cards"] = sorted({l["s"].strip() for l in ls if l["x"] < 0.45 and 0.74 < l["y"] < 0.86
                                and re.search(r"[A-Za-z]{3,}", l["s"]) and l["s"].strip() not in ("BEST", "Free")})
        info["card_prices"] = sorted({re.sub(r"\s+", " ", l["s"].strip()) for l in ls if re.match(r"TRY\s*\d", l["s"])})
        prices = [num(l["s"]) for l in ls if 0.3 < l["x"] < 0.6 and 0.45 < l["y"] < 0.65]
        info["price"] = next((p for p in prices if p and 100 <= p <= 9999), None)
    elif has("You Failed") or has("Try Again"):
        info["screen"] = "failed"
    elif has("COMPLETED") or (has("REWARDS") and has("Continue")):
        info["screen"] = "complete"
        info["x2"] = any(0.55 < l["x"] < 0.85 and 0.62 < l["y"] < 0.72 and re.search(r"\d", l["s"]) for l in ls)
        rew = [num(l["s"]) for l in ls if 0.4 < l["x"] < 0.7 and 0.5 < l["y"] < 0.63]
        info["reward"] = next((v for v in rew if v), None)
    elif has("Enjoying Pixel Flow") or has("rate it on the"):
        info["screen"] = "rating_prompt"  # iOS "Enjoying Pixel Flow? ... App Store" prompt, not an ad
    elif info["ad_mark"]:
        info["screen"] = "ad_or_other"
    elif info["level"] is not None and (info["coins"] is not None or info["slots"] is not None):
        info["screen"] = "gameplay"
    elif any(l["s"].strip() == "Play" and 0.65 < l["y"] < 0.85 for l in ls) or \
            (any(l["s"].strip() == "Start" and l["y"] > 0.93 for l in ls) and
             any(re.fullmatch(r"\d{1,3}", l["s"].strip()) and 0.4 < l["x"] < 0.6 for l in ls)):
        info["screen"] = "home"
        nodes = [(int(l["s"]), l["y"]) for l in ls if re.fullmatch(r"\d{1,3}", l["s"].strip())
                 and 0.42 < l["x"] < 0.58 and 0.12 < l["y"] < 0.8]
        info["labels"] = []
        for l in ls:
            if LABEL.match(l["s"].strip()) and 0.35 < l["x"] < 0.65 and nodes:
                y_node = l["y"] - 0.06  # the pill hangs under its own node; nodes are 0.18 apart, higher up = later
                lv0, y0 = min(nodes, key=lambda n: abs(n[1] - y_node))
                info["labels"].append((lv0 + round((y0 - y_node) / 0.18), l["s"].strip()))
    elif has("Loading") and (has("FLOW") or len(ls) <= 3):
        info["screen"] = "loading"
    elif any(w in text for w in UI_WORDS):
        info["screen"] = "menu"
    elif len(ls) >= 2:
        info["screen"] = "ad_or_other"
    else:
        info["screen"] = "blank"
    return info


def parse(path):
    frames = [frame_info(json.loads(l)) for l in open(path, encoding="utf-8")]
    rec = path.stem
    attempts, offers, ads, labels = [], [], [], []
    att = None
    i, n = 0, len(frames)

    def level_now():
        if att and att["reads"]:
            return max(set(att["reads"]), key=att["reads"].count)
        return attempts[-1]["level"] if attempts else None

    def close(result, t):
        nonlocal att
        if att and att["frames"] < 3 and att["offers"] == 0:
            att = None  # a stray HUD frame between screens, not an attempt
            return
        if att:
            att.pop("coins_last", None)
            reads = att.pop("reads")
            if reads:  # the most frequent header reading wins; single misreads do not split an attempt
                att["level"] = max(set(reads), key=reads.count)
            att.update(result=result, end_t=t)
            attempts.append(att)
            att = None

    while i < n:
        f = frames[i]
        s = f["screen"]
        for lv, lab in f.get("labels", []):
            labels.append({"recording": rec, "t": f["t"], "level": lv, "label": lab})
        if s == "gameplay":
            if att is None:
                att = {"recording": rec, "level": None, "start_t": f["t"], "coins_start": f["coins"], "offers": 0,
                       "continues": 0, "reads": [], "frames": 0, "x2_offered": None, "reward": None,
                       "coins_at_complete": None}
            elif att["reads"] and f["level"] != max(set(att["reads"]), key=att["reads"].count) and \
                    f["level"] is not None and att["reads"].count(f["level"]) == 0 and \
                    all(frames[k]["level"] == f["level"] for k in range(i, min(n, i + 3))):
                close("cut", f["t"])  # a different level on screen for 3 frames: the last attempt ended off camera
                att = {"recording": rec, "level": None, "start_t": f["t"], "coins_start": f["coins"], "offers": 0,
                       "continues": 0, "reads": [], "frames": 0, "x2_offered": None, "reward": None,
                       "coins_at_complete": None}
            att["frames"] += 1
            if f["level"]:
                att["reads"].append(f["level"])
            if att["coins_start"] is None:
                att["coins_start"] = f["coins"]
            if f["coins"] is not None:
                att["coins_last"] = f["coins"]
        elif s == "home" and att:
            close("left", f["t"])
        elif s.startswith("fail_"):
            # one fail episode = consecutive fail screens (gaps of up to 3 frames allowed, e.g. "Hold to See the Game")
            j, steps, cards, cprices, prices, last = i, [], set(), set(), [], i
            while j < n and j - last <= 3:
                if frames[j]["screen"].startswith("fail_"):
                    st = frames[j]["screen"]
                    if not steps or steps[-1] != st:
                        steps.append(st)
                    cards |= set(frames[j].get("cards", []))
                    cprices |= set(frames[j].get("card_prices", []))
                    if frames[j].get("price"):
                        prices.append(frames[j]["price"])
                    last = j
                j += 1
            # bought = play resumes (3+ gameplay frames with no fail screen right after) or the level is won,
            # before any "You Failed" / home screen
            bought, after = False, None
            for k in range(last + 1, min(n, last + 15)):
                sk = frames[k]["screen"]
                if sk in ("failed", "home"):
                    break
                if sk == "complete" or (sk == "gameplay" and all(frames[x]["screen"] == "gameplay"
                                                                 for x in range(k, min(n, k + 3)))):
                    bought = True
                    after = next((frames[x]["coins"] for x in range(k, min(n, k + 8)) if frames[x]["coins"]), None)
                    break
            bal = next((frames[x]["coins"] for x in range(i, last + 1) if frames[x]["coins"]), None)
            offers.append({"recording": rec, "level": level_now(), "t": f["t"], "seconds": last - i + 1,
                           "steps": ">".join(steps), "cards": "+".join(sorted(cards)),
                           "card_prices": "+".join(sorted(cprices)),
                           "price": max(set(prices), key=prices.count) if prices else None, "balance": bal,
                           "decision": "bought" if bought else "declined", "balance_after": after})
            if att:
                att["offers"] += 1
                att["continues"] += int(bought)
                if not bought:
                    close("fail", f["t"])
            i = last + 1
            continue
        elif s == "failed":
            close("fail", f["t"])
        elif s == "complete":
            if att:
                att["x2_offered"] = f.get("x2", False)
                att["reward"] = f.get("reward")
                # a bought continue changes the balance mid-attempt (L25: 1960 -> 1060), so fall back to the
                # last balance seen in play, not the starting one
                att["coins_at_complete"] = f["coins"] or att.get("coins_last") or att.get("coins_start")
                close("win", f["t"])
            # the x2 button and the reward can animate in a second after "COMPLETED!"
            while i + 1 < n and frames[i + 1]["screen"] == "complete":
                i += 1
                if attempts and attempts[-1]["result"] == "win":
                    attempts[-1]["x2_offered"] = attempts[-1]["x2_offered"] or frames[i].get("x2", False)
                    attempts[-1]["reward"] = attempts[-1]["reward"] or frames[i].get("reward")
        elif s == "ad_or_other":
            j = i
            while j < n and frames[j]["screen"] in ("ad_or_other", "blank"):
                j += 1
            dur = frames[j - 1]["t"] - f["t"] + 1
            # game menus are skipped too: from L71 the Fire Quest page sits between the win card and the ad
            # (audit 2 Dec: the unmarked Getir ad after the L77 win was missed because prev was "menu")
            prev = next((frames[x]["screen"] for x in range(i - 1, max(-1, i - 20), -1)
                         if frames[x]["screen"] not in ("blank", "loading", "menu")), None)
            marked = any(frames[x]["ad_mark"] for x in range(i, j))
            # audit 1 Dec: product-catalogue ads (Massimo Dutti after L58 fail and L59 win) carry no badge or
            # call to action in the OCR, so an unmarked run of 5+ s straight after a win or fail screen also counts
            if dur >= 2 and (marked or (dur >= 5 and prev in ("complete", "failed", "fail_offer", "fail_warn"))):
                ads.append({"recording": rec, "t": f["t"], "seconds": dur, "after_screen": prev, "level": level_now(),
                            "first_text": next((frames[x]["text"][:60] for x in range(i, j) if frames[x]["text"]), "")})
            i = j
            continue
        i += 1
    close("cut", frames[-1]["t"] if frames else 0)
    # an attempt whose level was never read takes it from the next attempt (one less if it was won)
    for a, b in zip(attempts[::-1][1:], attempts[::-1]):
        if a["level"] is None and b["level"] is not None:
            a["level"] = b["level"] - 1 if a["result"] == "win" else b["level"]
    # a level left without a captured win screen counts as passed when the same recording goes on with the next one
    # (level 13 on 27 Nov: slots 5/5, then the game's loading screen and the home path already on level 14)
    for a, b in zip(attempts, attempts[1:]):
        if a["result"] in ("left", "cut") and a["level"] and b["level"] == a["level"] + 1:
            a["result"] = "pass_no_screen"
    gameplay = [f for f in frames if f["screen"] == "gameplay"]
    bottom_ad_share = (sum(f["bottom_ad"] for f in gameplay) / len(gameplay)) if gameplay else None
    return frames, attempts, offers, ads, labels, bottom_ad_share


def main():
    all_att, all_off, all_ads, all_lab = [], [], [], []
    print(f"{'recording':40} {'levels':>9} {'att':>4} {'win':>4} {'fail':>4} {'offers':>6} {'bought':>6} "
          f"{'ads>=2s':>7} {'bottom_ad%':>10}")
    for p in sorted(OCR.glob("*.jsonl")):
        frames, att, off, ads, lab, bshare = parse(p)
        lv = [a["level"] for a in att if a["level"]]
        print(f"{p.stem:40} {(f'{min(lv)}-{max(lv)}' if lv else '-'):>9} {len(att):4} "
              f"{sum(a['result'] == 'win' for a in att):4} {sum(a['result'] == 'fail' for a in att):4} "
              f"{len(off):6} {sum(o['decision'] == 'bought' for o in off):6} {len(ads):7} "
              f"{(f'{100 * bshare:.0f}' if bshare is not None else '-'):>10}")
        all_att += att
        all_off += off
        all_ads += ads
        all_lab += lab
    # one row per level and label; the label must be read on at least two home frames
    seen = {}
    for r in all_lab:
        key = (r["level"], r["label"])
        seen.setdefault(key, {"level": r["level"], "label": r["label"], "frames": 0,
                              "first_seen": f"{r['recording']}@{int(r['t'])}"})
        seen[key]["frames"] += 1
    label_rows = sorted((v for v in seen.values() if v["frames"] >= 2), key=lambda v: (v["level"], v["label"]))
    for name, rows in (("attempts", all_att), ("offers", all_off), ("ads", all_ads), ("labels", label_rows)):
        if rows:
            keys = list(dict.fromkeys(k for r in rows for k in r))
            with open(ROOT / "data" / f"{name}.csv", "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=keys)
                w.writeheader()
                w.writerows(rows)
    return all_att, all_off, all_ads, label_rows


if __name__ == "__main__":
    main()
