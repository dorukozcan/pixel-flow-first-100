# First-100-levels scorecard: Royal Kingdom, Color Block Jam and Pixel Flow (2 December 2026)

Same metric ids and definitions as the Royal Kingdom study's [PROTOCOL.md](https://github.com/dorukozcan/royal-kingdom-first-100/blob/main/PROTOCOL.md). The Royal Kingdom and Color Block Jam columns are summarised from their scorecards ([Royal Kingdom](https://github.com/dorukozcan/royal-kingdom-first-100/blob/main/scorecard.md), [Color Block Jam](https://github.com/dorukozcan/color-block-jam-first-100/blob/main/scorecard.md)).
Pixel Flow sources: "table" = computed from the tables in `data/` and checked by `analysis/check_numbers.py`; "observed" = read on the video frame, with its scope.
In Pixel Flow an attempt is lost when the conveyor runs out of space and the 900-coin continue is declined.

| Id | Metric | Royal Kingdom | Color Block Jam | Pixel Flow | Pixel Flow source |
|---|---|---|---|---|---|
| A1 | Game | Royal Kingdom | Color Block Jam | Pixel Flow | observed |
| A2 | Platform and store | iOS, Türkiye store | iOS, Türkiye store | iOS, Türkiye store | observed |
| A3 | Played | 2026-11-04 to 2026-11-11 | 2026-11-20 to 2026-11-23 | 2026-11-27 to 2026-12-01 | observed |
| A4 | Levels covered | 1-100 | 1-100 | 1-100 | table |
| A5 | Attempts / failed attempts | 179 / 79 | 101 / 1, plus 1 attempt cut by the end of a recording | 115 / 15 (113 attempts on the recordings, levels 88 and 89 from my play notes) | table |
| A6 | Real money spent | 0 | 0 | 0 | observed |
| B1 | First level with a fail | 9 | 59 | 25 | table |
| B2 | First level with 3 or more fails | 12 | none | 35 | table |
| B3_1 | Levels 1-25: fails per level / first-try wins | 0.56 / 15 of 25 | 0.00 / 25 of 25 | 0.04 / 24 of 25 | table |
| B3_26 | Levels 26-50: fails per level / first-try wins | 0.16 / 23 of 25 | 0.00 / 25 of 25 | 0.28 / 21 of 25 | table |
| B3_51 | Levels 51-75: fails per level / first-try wins | 1.24 / 17 of 25 | 0.04 / 24 of 25 | 0.08 / 23 of 25 | table |
| B3_76 | Levels 76-100: fails per level / first-try wins | 1.20 / 13 of 25 | 0.00 / 24 of 25 | 0.20 / 22 of 25 | table |
| B4 | Most attempts on one level | 11 (level 57) | 2 (level 59) | 4 (levels 35 and 90) | table |
| B5 | Levels that took 5 or more attempts | 7 | 0 | 0 | table |
| B6 | Levels on which lives ran out | 8 | none seen | none seen; lives exist ("Join a team to get free lives" on level 61) | observed |
| C1 | First continue offer | +5 moves for 900 coins | +20 seconds for 900 coins | "Clear conveyor and open up slots to keep playing!" for 900 coins | observed |
| C2 | How the offer changes | first offer of each attempt grew in five-move steps on retries, reaching an observed maximum of +35; price 900 | a second screen in the same time-out at the same 900 coins: a loss reminder or an upgrade | did not change: the same text and 900 coins on all 22 offers; only the real-money cards beside it changed by day | observed, table |
| C3 | Extras | 2 Electro Balls from the second step | 3 rockets on the upgraded second screen | none with the coin continue; the Fail Offer card (TRY 299.99) bundles 2,700 coins with four boosters | observed |
| C4 | Second continue in the same attempt | 1,900 coins for +5 moves and 1 Rocket, seen once | none seen | none seen: one offer per attempt at most | table |
| C5 | What the offer reacts to | no change seen with distance to goal, balance or streak | first screen identical at all 6 time-outs | no change seen with balance (360 to 2,010), attempt number or what was at stake | observed |
| C6 | When the balance is short | the button opens the shop; cheapest pack 1,000 coins for TRY 99.99 | not seen | not tested: I closed the offer every time the balance was short | observed |
| C7 | Friction on declining | with a streak or event at stake, a loss screen before the second tap (23 of 23) | closing the first screen opened a second screen 4 of 4 times | a loss warning ("You will lose ...") appeared in 8 of the 21 flows with known warning status: I lost after 7 and bought on it once (level 63) | table |
| C8 | Ad-funded continue | none seen in 82 logged offers | none at 6 time-outs | none at 22 offers; the rewarded video sits on the win screen instead (x2) | observed |
| C9 | Logged offer screens / continues bought | 82 / 9 | 10 screens at 6 time-outs / 5 | 22 offer flows / 7 continues bought (21 flows and 6 continues on the recordings; the level 89 continue from my play notes, consistent with the balance) | table |
| C10 | Offers the balance covered: bought | 7 of 19 offer screens | 5 of 10 offer screens (5 of 6 time-outs) | 7 of 8 | table |
| C11 | Offers the balance did not cover: bought | 0 of 59 | none (0 of 0) | 0 of 14 | table |
| C12 | Median seconds on the offer: bought / declined | 2 / 3, per offer screen | 8 / 18 per time-out flow | 4 / 4 per offer flow, from the first to the last offer frame read by OCR (n = 6 / 15, recorded flows; column `seconds_on_offer`) | table |
| C13 | Near-miss offers | 9 of 73 | not measured | not measured (pixels left at the offer were not logged); short of coins by 60 or less: 5 of the 14 offers I could not afford | table |
| D1 | Coin income per level: level rewards / non-level coin rewards | 36.2 / 38.4 (levels 15-100) | 40.0 / 23.8 | 40.0 / 26.8 (2,680 coins from 11 balance steps) | table |
| D2 | Share of coin income from non-level coin rewards | 51% | 37% (derived estimate) | 40% (derived from balance steps; 2,130 coins matched to event rewards on the frames) | table |
| D3 | First continue price in average level rewards | 24.8 | 22.5 | 22.5 | table |
| D4 | Coins spent on continues as a share of coin income | 98% (levels 15-100) | 71% (derived estimate) | 94% (6,300 of 6,680); Add Tray took another 18% (1,200) | table |
| D5 | First real-money offer | level 13: starter pack, TRY 49.99 | Block Pass with a paid Golden Ticket track, introduced at L36; first priced offer at the first time-out (L51) | on the first offer screen (level 25): Fail Offer TRY 299.99; pop-up offers before it were not itemized | observed |
| D6 | Lives | 5 lives, 30 minutes each; refill 900 coins | 5 lives on the home screen at the L50 checkpoint | never ran out; refill price not seen | observed |
| E1 | Win-streak feature | Magic Pots from level 32, 5 stages | Cloud Rise from L66: "Beat levels without failing", 3 stages | Pixel Arena streak from level 31; Fire Quest from level 71 ("Beat 7 levels without failing"; paid 1,000 coins after level 77 and 830 after level 87); a Medal Rush streak named on the level 90 loss screen | observed |
| E2-E5 | Streak metrics | derived | not computed yet | not computed yet | n/a |
| F1 | Special levels | every 5th level Kingdom or Dark Kingdom; x4 hard, x9 super hard | from L19, levels ending in 9 VERY HARD and in 4 HARD | from level 15 every 5th level: Hard on 15, 25 ... 95, Very Hard on 20, 30, 40, 60, 70, 80, 90, Ultra Hard on 50 and 100; 12 of the 15 losses on labelled levels | table |
| F2 | Levels that introduce a new item | 1, 4, 7, 11, 16, 21, 31, 41, 51, 61, 71, 81, 91 | Ice Door after L5, Ice Block after L9 | Surprise Pig (8), Connected Pig (14), Hard Pixels (31), Locks and Keys (41), Gate (51), Pixel Pipe (71), a new feature at 91 (name not read) | observed |
| F3 | In-level boosters first usable on levels | 8, 12, 17, 23, 28 | 6, 8, 12, 16 | Add Tray introduced on level 7 (300 coins when bought); others not itemized | observed (partial) |

## Checks behind the Pixel Flow column

- **Coin ledger closes:** start 1,000 + level rewards 4,000 (100 wins x 40) + 11 other steps 2,680 (2,130 matched on the frames: Fire Quest 1,830, Pixel Pass 100, Fairy Forest 100, Pixel Race 100; 550 not yet matched) - 7 continues 6,300 - 4 Add Trays 1,200 = 180: 140 on the level 100 win screen plus its 40-coin reward.
- **Purchases match balance drops:** every recorded continue is a 900-coin drop on the offer screen (levels 25, 28, 45, 63, 80 and 83); the level 89 continue, from my play notes, matches the 900-coin drop in the balance between recordings. Every Add Tray is a 300-coin drop during play (levels 90, 95 twice and 100).
- **Ads:** no full-screen ad before the level 19 win; from then on one followed 76 of the 79 wins whose next screen was recorded and all 14 such losses. The shortest gap between consecutive ads in the same recording was 63 seconds. The x2 rewarded button showed on all 88 win screens checked from level 10 and was never pressed.
- **Open items:** match the last 550 coins of event rewards to their frames; streak metrics (E2-E5); the boosters after Add Tray (F3); the name of the level 91 feature (F2). Game version 0.39.0 (build 893), read on the game's settings screen during the study.
