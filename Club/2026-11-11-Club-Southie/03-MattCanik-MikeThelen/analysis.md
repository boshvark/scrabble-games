# Scrabble Game Analysis: Matt Canik vs. Mike Thelen

- **Final Score:** Matt Canik 408 – Mike Thelen 453
- **Lexicon:** `WOW24`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 7 | 3.2% | 3/1/2 | 3.10 | 1775 | 2 |
| MAGPIE | MikeThelen | 13 | 6 | 4.7% | 1/3/2 | 3.70 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (81) | `DEEFLNT` | `I5 FLEET` (22, lv `DN`) | 🟡 Small: `I3 LEFT` (19, 0.9%) | 🟡 Suboptimal: `I3 LEFT` (19, 0.1%) | - |
| 2 | Early (69) | `ADNORSX` | `15H AX(E)D` (36, lv `NORS`) | 🟡 Small: `I11 DOX` (41, 2.8%) | 🟠 Medium: `I11 DOX` (41, 3.5%) | - |
| 3 | Early (63) | `?ELNORS` | `11E bORNE(O)LS` (78) | ✅ Optimal | ✅ Optimal | 18:00 |
| 4 | Early (52) | `AABEGOY` | `N10 BO(O)GEY` (36, lv `AA`) | ✅ Optimal | 🟡 Small: `F10 G(O)OEY` (36, 1.0%) | 16:00 |
| 5 | Middle (44) | `AAAEHSU` | `10E AHA` (30, lv `AESU`) | ✅ Optimal | ✅ Optimal | 15:00 |
| 6 | Middle (34) | `AEEPSUY` | `F13 AY` (28, lv `EEPSU`) | ✅ Optimal | ✅ Optimal | - |
| 7 | Middle (29) | `AEEIPSU` | `N4 EAU` (13, lv `EIPS`) | 🟡 Small: `J6 PI` (24, 1.8%) | 🟠 Medium: `J6 PI` (24, 4.1%) | 12:00 |
| 8 | Middle (22) | `EIPRSTT` | `M2 TIP` (15, lv `ERST`) | 🟠 Medium: `J3 PIT` (11, 5.6%) | ❌ Large: `K7 P(H)T` (11, 9.6%) | 6:00 |
| 9 | Middle (15) | `AEEKRST` | `G3 KA` (15, lv `EERST`) | ❌ Large: `I13 KE(X)` (32, 14.9%) | 🟠 Medium: `I13 KE(X)` (32, 6.9%) | 4:20 |
| 10 | Middle (11) | `EENRSTV` | `2A VENTERS` (81) | ✅ Optimal | ✅ Optimal | 3:52 |
| 11 | EarlyPE (3) | `CGILOST` | `F8 C(OHO)` (9, lv `GILOST`) | ❌ Large: `6G G(AL)` (4, 9.5%) | ❌ Large: `F4 COL` (14, 35.3%) | ⏱️ 2:30 |
| 12 | Endgame (0) | `GILOSTV` | `12A VLOGS` (36, lv `IT`) | ✅ Optimal | ✅ Optimal | - |
| 13 | Endgame (0) | `IT` | `O1 IT` (42) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost a 408-453 game against Matt Canik, registering a Macondo mistake index of 3.10 and a MAGPIE mistake index of 3.70 with multiple medium and large errors. Despite converting strong mid-game scoring opportunities like 11E bORNE(O)LS and 2A VENTERS, inaccurate dumping plays and sub-optimal board management in the pre-endgame allowed the opponent to secure the win. The analysis indicates costly inaccuracies in rack management and board control during the middle and late phases.

## Key Mistake Patterns & Top Takeaways

1. Avoid passive low-scoring dumps like N4 EAU when holding flexible combinations that support better scoring and leave retention.
2. Prioritize tactical flexibility in the late middle game instead of committing to low-impact plays like G3 KA that sacrifice significant equity.
3. Manage the clock effectively into the pre-endgame to prevent severe time-trouble inaccuracies such as the large mistake on turn 11.

## Clock & Time-Trouble Review

Clock pressure became a clear factor entering the late phases, with the player dropping to 2:30 on turn 11 where a large error was committed under time trouble. Earlier turns maintained adequate time reserves above three minutes, but the critical pre-endgame lapse coincided directly with dwindling clock time.

## Turn-by-Turn Coaching Notes

### Turn 1 (`DEEFLNT` — Early, Bag: 81)

- **Played:** `I5 FLEET` (22, lv `DN`) — Macondo: 🟡 Small (0.9%, -1.7 eq) | MAGPIE: 🟡 Suboptimal (0.1%, -0.2 eq)
- **Optimal:** `I3 LEFT` (19, lv `DEN`)
- **Coaching:** Both engines agree that playing I5 FLEET leaving DN is a minor inaccuracy compared to I3 LEFT.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>I3 LEFT</code> (19) | Rack: <code>DEEFLNT</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: I3 LEFT](./boards/turn-01-I3-LEFT.svg)

</details>

### Turn 2 (`ADNORSX` — Early, Bag: 69)

- **Played:** `15H AX(E)D` (36, lv `NORS`) — Macondo: 🟡 Small (2.8%, -5.9 eq) | MAGPIE: 🟠 Medium (3.5%, -8.1 eq)
- **Optimal:** `I11 DOX` (41, lv `ANRS`)
- **Coaching:** Playing 15H AX(E)D is deemed suboptimal by both engines, with MAGPIE flagging it as a medium mistake for missing the higher-scoring I11 DOX.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>I11 DOX</code> (41) | Rack: <code>ADNORSX</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: I11 DOX](./boards/turn-02-I11-DOX.svg)

</details>

### Turn 3 (`?ELNORS` — Early, Bag: 63 | Clock: 18:00)

- **Played:** `11E bORNE(O)LS` (78) — ✅ Optimal
- **Optimal:** `11E bORNE(O)LS` (78)
- **Coaching:** Both engines evaluate 11E bORNE(O)LS as the optimal bingo play, clearing the rack perfectly.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>11E bORNE(O)LS</code> (78) | Rack: <code>?ELNORS</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 11E bORNE(O)LS](./boards/turn-03-11E-bORNEOLS.svg)

</details>

### Turn 4 (`AABEGOY` — Early, Bag: 52 | Clock: 16:00)

- **Played:** `N10 BO(O)GEY` (36, lv `AA`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.0%, -1.5 eq)
- **Optimal (Macondo):** `N10 BO(O)GEY` (36, lv `AA`)
- **Optimal (MAGPIE):** `F10 G(O)OEY` (36, lv `AAB`)
- **Coaching:** Macondo rates N10 BO(O)GEY as optimal, while MAGPIE prefers F10 G(O)OEY as a small error.

<details>
<summary>Boards on Turn 4 — Macondo: <code>N10 BO(O)GEY</code> (36) | MAGPIE: <code>F10 G(O)OEY</code> (36) | Rack: <code>AABEGOY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `N10 BO(O)GEY` (36)

![Turn 4 Board (Macondo): N10 BO(O)GEY](./boards/turn-04-N10-BOOGEY.svg)

**MAGPIE Optimal:** `F10 G(O)OEY` (36)

![Turn 4 Board (MAGPIE): F10 G(O)OEY](./boards/turn-04-F10-GOOEY.svg)

</details>

### Turn 5 (`AAAEHSU` — Middle, Bag: 44 | Clock: 15:00)

- **Played:** `10E AHA` (30, lv `AESU`) — ✅ Optimal
- **Optimal:** `10E AHA` (30, lv `AESU`)
- **Coaching:** Both engines agree that 10E AHA is the optimal play for the given rack.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>10E AHA</code> (30) | Rack: <code>AAAEHSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 10E AHA](./boards/turn-05-10E-AHA.svg)

</details>

### Turn 6 (`AEEPSUY` — Middle, Bag: 34)

- **Played:** `F13 AY` (28, lv `EEPSU`) — ✅ Optimal
- **Optimal:** `F13 AY` (28, lv `EEPSU`)
- **Coaching:** Both engines confirm F13 AY is the optimal continuation to manage the heavy vowel rack.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>F13 AY</code> (28) | Rack: <code>AEEPSUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: F13 AY](./boards/turn-06-F13-AY.svg)

</details>

### Turn 7 (`AEEIPSU` — Middle, Bag: 29 | Clock: 12:00)

- **Played:** `N4 EAU` (13, lv `EIPS`) — Macondo: 🟡 Small (1.8%, -3.4 eq) | MAGPIE: 🟠 Medium (4.1%, -7.0 eq)
- **Optimal:** `J6 PI` (24, lv `AEESU`)
- **Coaching:** Both engines penalize N4 EAU, with MAGPIE classifying it as a medium mistake for missing J6 PI.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>J6 PI</code> (24) | Rack: <code>AEEIPSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: J6 PI](./boards/turn-07-J6-PI.svg)

</details>

### Turn 8 (`EIPRSTT` — Middle, Bag: 22 | Clock: 6:00)

- **Played:** `M2 TIP` (15, lv `ERST`) — Macondo: 🟠 Medium (5.6%, -9.1 eq) | MAGPIE: ❌ Large (9.6%)
- **Optimal (Macondo):** `J3 PIT` (11, lv `ERST`)
- **Optimal (MAGPIE):** `K7 P(H)T` (11, lv `EIRST`)
- **Coaching:** Both engines register a mistake for M2 TIP, with MAGPIE grading it as a large error compared to K7 P(H)T.

<details>
<summary>Boards on Turn 8 — Macondo: <code>J3 PIT</code> (11) | MAGPIE: <code>K7 P(H)T</code> (11) | Rack: <code>EIPRSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `J3 PIT` (11)

![Turn 8 Board (Macondo): J3 PIT](./boards/turn-08-J3-PIT.svg)

**MAGPIE Optimal:** `K7 P(H)T` (11)

![Turn 8 Board (MAGPIE): K7 P(H)T](./boards/turn-08-K7-PHT.svg)

</details>

### Turn 9 (`AEEKRST` — Middle, Bag: 15 | Clock: 4:20)

- **Played:** `G3 KA` (15, lv `EERST`) — Macondo: ❌ Large (14.9%, -17.8 eq) | MAGPIE: 🟠 Medium (6.9%, -9.9 eq)
- **Optimal:** `I13 KE(X)` (32, lv `AERST`)
- **Coaching:** Both engines flag G3 KA as a significant error, missing the much stronger I13 KE(X).

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>I13 KE(X)</code> (32) | Rack: <code>AEEKRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: I13 KE(X)](./boards/turn-09-I13-KEX.svg)

</details>

### Turn 10 (`EENRSTV` — Middle, Bag: 11 | Clock: 3:52)

- **Played:** `2A VENTERS` (81) — ✅ Optimal
- **Optimal:** `2A VENTERS` (81)
- **Coaching:** Both engines agree that 2A VENTERS is the optimal bingo play to clear the rack.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>2A VENTERS</code> (81) | Rack: <code>EENRSTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 2A VENTERS](./boards/turn-10-2A-VENTERS.svg)

</details>

### Turn 11 (`CGILOST` — EarlyPE, Bag: 3 | Clock: ⏱️ 2:30)

- **Played:** `F8 C(OHO)` (9, lv `GILOST`) — Macondo: ❌ Large (9.5%, -12.8 eq) | MAGPIE: ❌ Large (35.3%)
- **Optimal (Macondo):** `6G G(AL)` (4, lv `CILOST`)
- **Optimal (MAGPIE):** `F4 COL` (14, lv `GIST`)
- **Coaching:** Under time pressure with 2:30 remaining, F8 C(OHO) is flagged by both engines as a large mistake.

<details>
<summary>Boards on Turn 11 — Macondo: <code>6G G(AL)</code> (4) | MAGPIE: <code>F4 COL</code> (14) | Rack: <code>CGILOST</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `6G G(AL)` (4)

![Turn 11 Board (Macondo): 6G G(AL)](./boards/turn-11-6G-GAL.svg)

**MAGPIE Optimal:** `F4 COL` (14)

![Turn 11 Board (MAGPIE): F4 COL](./boards/turn-11-F4-COL.svg)

</details>

### Turn 12 (`GILOSTV` — Endgame, Bag: 0)

- **Played:** `12A VLOGS` (36, lv `IT`) — ✅ Optimal
- **Optimal:** `12A VLOGS` (36, lv `IT`)
- **Coaching:** Both engines agree that 12A VLOGS is the optimal endgame play.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>12A VLOGS</code> (36) | Rack: <code>GILOSTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 12A VLOGS](./boards/turn-12-12A-VLOGS.svg)

</details>

### Turn 13 (`IT` — Endgame, Bag: 0)

- **Played:** `O1 IT` (42) — ✅ Optimal
- **Optimal:** `O1 IT` (42)
- **Coaching:** Both engines confirm O1 IT is the optimal way to close out the game.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>O1 IT</code> (42) | Rack: <code>IT</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: O1 IT](./boards/turn-13-O1-IT.svg)

</details>
