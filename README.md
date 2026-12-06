# Out of space in Pixel Flow

On level 90 of Pixel Flow I ran out of space with 890 coins, and continuing cost 900. It happened three times in a row. On the fourth attempt I spent 300 coins on Add Tray, an extra tray for the conveyor, while I could still play, and I won the level. That raises a product question: when a player cannot afford the continue, does a reminder of the cheaper tool at the start of the next attempt help them pass the level, or does it only make them spend more?

![Level 90: the offer I could not afford, the next attempt, Add Tray for 300 coins, and the win](figures/level_90.png)

This is an independent player study of one new account's first 100 levels (iPhone, Türkiye App Store, 27 November to 1 December 2026), not affiliated with Loom Games. I played the first 100 levels on a new account with screen recording on, spent no real money and turned what happened into tables. It follows the method of my [Royal Kingdom](https://github.com/dorukozcan/royal-kingdom-first-100) and [Color Block Jam](https://github.com/dorukozcan/color-block-jam-first-100) first-100 studies.

**What I observed**

- **Scope.** 115 attempts, 113 of them on the recordings and 2 from my play notes: 100 wins and 15 losses. 12 of the 15 losses came on levels the game labelled Hard, Very Hard or Ultra Hard. From level 15 every fifth level carried a label: Hard on 15, 25, 35 and so on to 95, Very Hard on 20, 30, 40, 60, 70, 80 and 90, Ultra Hard on 50 and 100.
- **One continue offer, one price.** Running out of space always opened the same offer: "Clear conveyor and open up slots to keep playing!" for 900 coins, next to real-money cards (Fail Offer, 2,700 coins for TRY 299.99, on most; Black Friday TRY 149.99, Cyber Monday Offer TRY 99.99 and Christmas Pass TRY 499.99 on some days). There were 22 offers, 21 of them on the recordings. My balance covered 8 and I bought 7: six on the recordings, and one on level 89 that comes from my play notes and matches the 900-coin drop in the balance. The covered offer I closed was my first loss at level 25, where I wanted to try again on my own.
- **Short of coins.** The other 14 offers came when I had less than 900 coins, on 9 different levels. Three times on level 90 I was 10 coins short; on level 57 I was 60 short and on level 58, 20.
- **Add Tray.** Add Tray is an in-level tool the game introduces at level 7: for 300 coins it adds a sixth tray to the conveyor (the counter goes from n/5 to n/6). I first bought it on the fourth attempt at level 90 and won. In all I bought it in 4 attempts and won 3: at level 95 I bought it and still lost, then bought it again and won.
- **Level 35.** Three losses in a row with 560 coins, 340 short of the continue. At each loss, one or two of the five waiting slots held a pig with 0 ammo that was linked to a pig with ammo left. Details: [Level 35: what filled the slots](#level-35-what-filled-the-slots).
- **What a loss puts at stake.** Some loss screens said what I would lose: "You will lose the strike in Pixel Arena!" on level 35, and "You will lose your Medal Rush streak." followed by "You will lose your checkpoint progress." on level 90. From level 71 a Fire Quest event paid coins for 7 levels without a loss: 1,000 coins after level 77 and 830 after level 87.
- **The payment sheet.** Four times a quick tap on an offer screen opened Apple's payment sheet (levels 50, 57, 58 and 63). I cancelled each one. In my log, the sheet opening never meant I wanted to buy.
- **Ads.** There were no ads until the level 19 win. From then on, a full-screen ad followed 76 of the 79 wins whose next screen I recorded, and all 14 such losses. The shortest gap between consecutive ads in the same recording was 63 seconds. The three wins without one came 38 and 43 seconds after an ad (levels 21 and 32) or just after I started a recording (level 41). The median ad lasted 11 seconds; three playable ads stayed on screen for 87, 107 and 156 seconds, which may include time I spent away from the phone.
- **The x2 button.** The win screen offered x2 coins for a rewarded video on all 88 win screens checked from level 10. I never pressed it.

**In my own words** (my recollections after playing)

- On level 25 I had the coins, but I closed the first offer because I wanted to beat the level myself. At the second loss I gave in and bought.
- On level 35 I sent another pink while trays were free, to bring up the colours below it. Pink and white were not the colours I needed; most of what was left was other colours.
- At levels 80 and 83 I bought the continue to keep my streak. Losing a streak is a strong threat in games like this, and it pushed me towards buying.
- 900 coins rarely built up, so on level 90 I spent 300 coins on a tray while I could still play.
- I never pressed x2. I hate watching ads, the reward did not change that, and 40 more coins did not seem worth it.
- The payment sheet only ever opened by accident. These games are played fast, and a quick tap can land you there.

**The note.** One page: the level 90 decision, the continue offer, Add Tray, the ads around them, the comparison with Royal Kingdom and Color Block Jam, and the test I would run: [memo/out_of_space.pdf](memo/out_of_space.pdf) ([markdown](memo/out_of_space.md)).

This is one player's log. It shows what happened to me, not what happens on average.

## The test I would run (not run)

The question: for a player who cannot afford the 900-coin continue, does a reminder of Add Tray at the start of the next attempt help them pass the level, or does it only add spending?

- **Who.** Players with Add Tray unlocked who reach a level's first OUT OF SPACE screen holding 300 to 899 coins. They are assigned at random at that screen and stay in their arm.
- **Arms.** Control: the current flow. Treatment: when they retry that level, a short hint shows Add Tray and its 300-coin price while it can still be used, once per level.
- **Primary metric.** For each assigned player: did they beat the level of their first eligible offer before the session ended? Wins after a paid continue on the original attempt count. Everyone assigned stays in the denominator. A session ends when the app is closed or after 30 minutes without play.
- **Guardrails.** Coin spend, real-money purchases (the Fail Offer and coin packs) and D1/D7 return, each with a measurement window and an acceptable loss written down before launch.
- **What would change my mind.** Add Tray purchases rise without a worthwhile gain in level completion (then I would keep the current flow and check total coin spend per assigned player), or real-money purchases fall past their limit.
- **Decision.** The minimum lift and the guardrail limits are set before launch. The hint ships only if it clears the lift and stays within every guardrail; if the result is inconclusive, the current flow stays.
- **Why the start of the retry.** The 900-coin continue clears the conveyor and opens up slots; Add Tray adds one tray of capacity. From the recordings I cannot tell whether more capacity would let a player go on once the board is already stuck. I used Add Tray almost two minutes into the next attempt; I would test whether one hint at the start of that retry helps players pass the level.
- **Not from this data.** One account and four Add Tray attempts, three won and one lost, cannot give an effect size or a sample size.

## Level 35: what filled the slots

Level 35 is labelled Hard. I lost it three times in a row and won on the fourth attempt. Every attempt started with 560 coins, so all three continue offers were 340 coins out of reach (3 of the 14 short offers above). I bought no continue and no Add Tray on this level.

How a loss happens: I send pigs from the lanes onto the conveyor, and each pig shoots the cubes of its own colour. The number on a pig is the ammo it has left. A pig that comes back with ammo waits in one of five slots. The counter by the conveyor shows how many of its five trays are free. In all three losses, the game said OUT OF SPACE when the five slots were full.

![Level 35: the slots before each of the three losses, and attempt 4 with the slots empty](figures/level_35.png)

- **What filled the slots.** In every loss, the slots held at least one pig with 0 ammo, linked to a pig that still had ammo: black 0 in attempt 1, cyan 0 and black 0 in attempt 2, cyan 0 in attempt 3. Linked pigs travel together, so a pig with nothing left to shoot came back with its partner and took a slot.
- **Room on the conveyor.** On the last frame before OUT OF SPACE, the counter read 4/5 in attempts 2 and 3: four of the five trays were free. In attempt 1 it read 0/5.
- **My choice in attempt 3.** The conveyor was empty and two slots were taken, by a pink with 10 and a white with 15. I sent another pink, to bring up the colours behind it while trays were free. Some pigs further back showed only a question mark, so I could not see what would come. About 12 seconds later all five slots were full: pink 10, white 16, cyan 0 linked to white 19, and pink 2.
- **Attempt 4.** At the same point the slots held the same pink 10 and white 15, and the front row differed in one lane. This time I sent the purple and black pair first. Four slots filled here too; later all five were empty (panel 4), and I won. This is one player's run: it does not show why I won.

**The product question.** Should the game warn players before digging fills the slots, or let them learn it? I would measure first: when OUT OF SPACE opens, how often does a slot hold a pig with 0 ammo, and on which levels? I checked only these three losses. If it is common, the test I would consider is a one-time tip the first time a pig with 0 ammo takes a slot, judged on level completion, with coin and real-money spending as guardrails.

The slot contents and counter readings were read by eye on the frames; they are not in the tables. The attempts, balances and offers are, and `check_numbers.py` checks them.

## Level by level

![Levels 1 to 100: difficulty labels, losses, continue offers, Add Tray and ads](figures/first_100_levels.png)

## Compared with Royal Kingdom and Color Block Jam

| | Royal Kingdom | Color Block Jam | Pixel Flow |
|---|---|---|---|
| Attempts / lost attempts, levels 1-100 | 179 / 79 | 101 / 1, plus 1 cut by the end of a recording | 115 / 15 |
| First continue offer | +5 moves for 900 coins | +20 seconds for 900 coins | clear the conveyor for 900 coins |
| How the offer changes | grew in five-move steps on retries, reaching an observed maximum of +35 | a second screen in the same time-out, same price | it did not: 900 coins on all 22 offers |
| Offers the balance covered: bought | 7 of 19 offer screens | 5 of 10 offer screens (5 of 6 time-outs) | 7 of 8 offers |
| Cheaper tool I used instead | none | none | Add Tray for 300 coins: 4 attempts, 3 won |
| Ads | none in 21,713 recorded frames (levels 15-100) | rewarded button from level 15; banner and interstitials from level 19, an interstitial after 65 of 81 wins | x2 rewarded button from level 10; full-screen ads from level 19, after 76 of 79 wins |

The full scorecard, metric by metric with its source: [scorecard.md](scorecard.md).

## What is here

| Path | Contents |
|---|---|
| `memo/out_of_space.md`, `.pdf` | The one-page note |
| `figures/level_90.png` | The four level 90 moments at the top, each one frame of a recording, cropped to the game's screen. The captions repeat the tables |
| `figures/level_35.png` | The last frame before each of the three level 35 losses, and one frame of attempt 4, cropped to the game's screen. The rings mark pigs with 0 ammo |
| `figures/first_100_levels.png` | The level-by-level chart, drawn from the tables |
| `data/attempts.csv` | One row per attempt (115): level, attempt number, label, result, balance, continues, Add Tray purchases, the x2 button, the ad after it, source |
| `data/offers.csv` | One row per continue offer (22): balance, price, coins short, decision, seconds on the offer, real-money cards on the screen, source |
| `data/ads.csv` | One row per full-screen ad (90): the level it followed, after a win or a loss, its length and the time since the previous ad |
| `data/levels.csv` | One row per level (100): the difficulty label |
| `DATA_DICTIONARY.md` | Every column and how its values were obtained |
| `analysis/check_numbers.py` | Data checks: computes the numbers in this README from the tables and compares each with a fixed expected value |
| `analysis/make_figure.py` | Draws the level-by-level chart from the tables |
| `analysis/parse_pf.py` | Reads the game's screens from the OCR text: attempts, offers, wins, losses, balances and ads. It needs the OCR text, which is not published |
| `analysis/audit_recount.py` | An independent recount of the ads that does not use the parser's ad rules. It finds the same 90 |
| `analysis/x2_probe.py`, `analysis/probe.swift` | Read the x2 button from the colours of each win screen, because text recognition missed it |
| `memo/build_pdf.py` | Rebuilds the note's PDF from its markdown |
| `scorecard.md` | Royal Kingdom, Color Block Jam and Pixel Flow side by side, same metric ids |

## Reproduce the numbers

Python 3.8 or later. The checks need only the standard library:

```bash
python3 -I analysis/check_numbers.py
```

It should end with `data checks passed`. It computes values from the tables and compares each with a fixed expected value written into the script. It does not read this README, so it shows that the tables still give the reported numbers, not that the README quotes them correctly.

The figure needs matplotlib:

```bash
python3 analysis/make_figure.py
```

`python3 -I memo/build_pdf.py memo/out_of_space.md --max-pages 1` rebuilds the PDF; it uses Google Chrome's macOS path.

## How the data was made

1. Screen recordings: 12 recordings, 309 minutes, 27 November to 1 December 2026.
2. [`video_ocr.swift`](https://github.com/dorukozcan/royal-kingdom-first-100/blob/main/analysis/video_ocr.swift) from the Royal Kingdom repository takes one frame per second and runs Apple's on-device text recognition on it.
3. `parse_pf.py` recognises the game's screens by their fixed English text: the level header, OUT OF SPACE, the loss screen, the win screen and the coin balance. An ad is a run of frames between the game's own screens that shows an ad's badge or call to action, or, right after a win or a loss, a run of five seconds or more that is none of the game's screens. `audit_recount.py` recounts the ads without the parser's ad vocabulary, from the gaps between game screens, and agrees on the same 90.
4. The x2 button carries no text the OCR could read, so `x2_probe.py` reads its colour on each win screen.
5. I checked the recorded offer screens by eye. Prices and cards were read from the screen. One more continue, on level 89, comes from my play notes and is consistent with the balance change between recordings; the tables mark each row's origin in their `source` column. On level 35 I also read the slots and the conveyor counter by eye on the last frame before each offer.

The OCR tool is Swift and the analysis scripts are Python, written with Claude Code.

The coins add up. Starting from 1,000, plus 40 for each of the 100 wins, minus 900 for each of the 7 continues and 300 for each of the 4 Add Trays, plus 2,680 coins at 11 balance steps that are not level rewards, the balance comes to 180: 140 on the level 100 win screen plus its 40-coin reward. Of the 2,680, 2,130 is matched to event rewards on the frames (Fire Quest 1,830, Pixel Pass 100, Fairy Forest 100, Pixel Race 100); the other 550 is not yet matched.

## What is not here, and why

- The recordings and the OCR text. They show my account details, other players' names on leaderboards, notifications and other apps. The screenshots are single frames, cropped to the game's screen.
- My working notes. They are in Turkish and personal; the tables carry the structured fields, and the quotes above come from them.
- Recording file names and times of day.

## Limits

One player, one device, one store, prices in TRY. 15 losses and 22 offers in 100 levels, so the findings are examples, not rates. I knew I was recording, so my play may differ from a typical player's. Not done yet: matching the last 550 coins of event rewards to their frames. The game version was 0.39.0 (build 893), read on the game's settings screen during the study.

## Notes

Screenshots from Pixel Flow, listed on the App Store by Loom Games.

Doruk Özcan · [linkedin.com/in/doruk-ozcan](https://www.linkedin.com/in/doruk-ozcan)
