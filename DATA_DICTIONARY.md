# Data dictionary

Four tables in `data/`, all UTF-8 CSV with a header row. A blank cell means the value was not observed.

## attempts.csv (one row per attempt, 115)

| Column | Meaning |
|---|---|
| `level` | Level number, 1-100 |
| `attempt` | 1 for the first attempt at that level, 2 for the next, and so on |
| `label` | The difficulty label the game showed for the level (Hard, Very Hard, Ultra Hard); blank if none |
| `result` | `win` or `loss` |
| `coins_start` | Coin balance when the attempt started |
| `offers` | Continue offers (OUT OF SPACE screens) in the attempt |
| `continues_bought` | Continue offers bought with coins (900 each) |
| `add_tray_bought` | Add Tray purchases in the attempt (300 coins each), from the balance drop and the Add Tray screen |
| `coins_end` | Balance on the win screen, before the level reward; for a loss, the balance the next attempt started with |
| `x2_shown` | Whether the win screen showed the x2 rewarded-video button, read from the button's colours by `x2_probe.py`; blank for losses and for win screens not checked |
| `x2_pressed` | Whether I pressed x2. The level reward stayed 40 coins every time |
| `ad_after` | `yes` if a full-screen ad came between this attempt and the next one; `no` if I reached the next attempt without one; blank if the next screen was not recorded |
| `seconds_since_previous_ad` | Seconds from the end of the previous full-screen ad to the end of this attempt, when that ad is in the same recording |
| `source` | `recording`: read from the screen recordings; `notes`: from my play notes, checked against the coin balance before and after (levels 88 and 89) |

## offers.csv (one row per continue offer, 22)

| Column | Meaning |
|---|---|
| `level`, `attempt` | As in `attempts.csv` |
| `balance` | Coin balance on the offer screen |
| `price` | Coins asked for the continue ("Clear conveyor and open up slots to keep playing!") |
| `short_by` | Coins missing to pay the price, 0 if the balance covered it |
| `decision` | `bought` or `declined` |
| `balance_after` | Balance after buying; blank when declined |
| `loss_warning_screen` | Whether the offer flow included a second screen naming what I would lose ("You will lose ..."); blank if not read |
| `seconds_on_offer` | Seconds from the first to the last offer frame read by OCR in the flow, at one frame per second; blank if not recorded |
| `real_money_cards` | Real-money cards on the offer and loss screens, with the price each showed in TRY, read on the frames; blank if not read |
| `source` | `recording` or `notes`, as in `attempts.csv`. The one `notes` row is the level 89 continue: it matches the 900-coin drop in the balance between recordings |

## ads.csv (one row per full-screen ad, 90)

| Column | Meaning |
|---|---|
| `after_level` | The level of the win or loss the ad followed |
| `after` | `win` or `loss` |
| `seconds` | Seconds the ad was on screen in the recording, at one frame per second; for playable ads this includes the time until I closed them |
| `seconds_since_previous_ad` | Seconds from the end of the previous ad to the start of this one, when both are in the same recording |

## levels.csv (one row per level, 100)

| Column | Meaning |
|---|---|
| `level` | Level number |
| `label` | The difficulty label the game showed, blank if none |

## How values were obtained

`parse_pf.py` reads the text values (level headers, balances, prices, screen names) from Apple's on-device text recognition, run on one frame per second. The recorded offer screens and prices were checked by eye on the frame. The x2 button was read from pixel colours by `x2_probe.py` and `probe.swift`. Ad episodes were counted twice, by `parse_pf.py` and by the independent `audit_recount.py`, and the two lists match.
