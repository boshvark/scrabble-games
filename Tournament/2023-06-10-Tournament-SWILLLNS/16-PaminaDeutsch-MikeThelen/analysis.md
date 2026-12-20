# Scrabble Game Analysis: Pamina Deutsch vs. Mike Thelen

- **Final Score:** Pamina Deutsch 338 – Mike Thelen 414
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 17 | 7 | 2.7% | 4/4/2 | 4.80 | 1575 | 2 |
| MAGPIE | MikeThelen | 17 | 7 | 2.0% | 3/2/2 | 3.60 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (80) | `?BCCDEJ` | `(exch BCCJ)` (0, lv `?DE`) | ❌ Large: `8A BED(WARMER)` (51, 10.6%) | ❌ Large: `8A BED(WARMER)` (51, 11.8%) | - |
| 2 | Early (77) | `?DEEEEE` | `10B DEE` (19, lv `?EEE`) | ✅ Optimal | 🟡 Suboptimal: `(exch EEEE)` (0, 0.0%) | - |
| 3 | Early (70) | `?CEEEIY` | `12C EYE` (40, lv `?CEI`) | 🟠 Medium: `H1 EYEpIEC(E)` (86, 5.7%) | 🟡 Small: `H1 EYEpIEC(E)` (86, 2.2%) | 20:56 |
| 4 | Early (62) | `?CDEIIQ` | `13G Q(A)ID` (25, lv `?CEI`) | ✅ Optimal | ✅ Optimal | - |
| 5 | Early (55) | `?ACEEIO` | `15E COA(T)I` (7, lv `?EE`) | 🟠 Medium: `14E COI(R)` (19, 6.3%) | 🟠 Medium: `14E COI(R)` (19, 5.9%) | - |
| 6 | Middle (46) | `?AAAEET` | `L4 EAT` (19, lv `?AAE`) | 🟡 Small: `L4 AA` (15, 0.8%) | 🟡 Small: `L4 AA` (15, 1.7%) | - |
| 7 | Middle (41) | `?AAEILO` | `3F AEOLIAn` (61) | ✅ Optimal | ✅ Optimal | 11:58 |
| 8 | Middle (34) | `AABENOU` | `H1 AE(O)N` (15, lv `ABOU`) | ❌ Large: `2F BANE` (28, 8.4%) | ❌ Large: `2F BANE` (28, 7.5%) | - |
| 9 | Middle (29) | `?ABEJOU` | `J6 JO` (53, lv `?ABEU`) | ✅ Optimal | ✅ Optimal | 8:25 |
| 10 | Middle (25) | `?ABEHUW` | `2J HA` (28, lv `?BEUW`) | 🟠 Medium: `4D HUB` (24, 3.7%) | 🟠 Medium: `4D HUB` (24, 3.3%) | - |
| 11 | Middle (23) | `?BEEUWX` | `13B EX` (36, lv `?BEUW`) | 🟡 Small: `4D WEB` (24, 1.4%) | 🟡 Small: `1K BEaUX` (47, 0.9%) | - |
| 12 | Middle (17) | `?BENSUW` | `B13 (E)W` (20, lv `?BENSU`) | ✅ Optimal (`14A (A)W`, 20) | ✅ Optimal (`14A (A)W`, 20) | 3:56 |
| 13 | Middle (12) | `?BENSUY` | `M12 YE` (23, lv `?BNSU`) | 🟡 Small: `F2 (FAN)NY` (19, 0.2%) | ✅ Optimal (`F2 (FAN)NY`, 19) | ⏱️ 2:43 |
| 14 | EarlyPE (6) | `?BGNRSU` | `1K BURGS` (32, lv `?N`) | ✅ Optimal (`1K BRUNG`, 32) | ✅ Optimal | - |
| 15 | Endgame (0) | `?DGNOTV` | `14K DONG` (18, lv `?TV`) | ✅ Optimal | ✅ Optimal | - |
| 16 | Endgame (0) | `?TV` | `H7 V(E)T` (6, lv `?`) | 🟠 Medium: `O13 TaV` (21, +14 pts) | 🟡 Suboptimal: `O13 VaT` (21, +14 pts) | - |
| 17 | Endgame (0) | `?` | `6J (JET)e` (10) | 🟡 Small: `5K (ZA)g` (11, +1 pts) | 🟡 Suboptimal: `5K (ZA)g` (11, +1 pts) | - |

---

## High-Level Summary

Mike Thelen lost this 17-turn game to Pamina Deutsch by a score of 414 to 338. Macondo and MAGPIE evaluated Mike's play with a mistake index of 4.80 and 3.60 respectively, reflecting multiple large and medium inaccuracies. Costly execution errors on rack management and endgame tile valuation prevented a competitive finish.

## Key Mistake Patterns & Top Takeaways

1. Prioritize heavy tile exchanges over deeply flawed scoring plays when holding congested racks like ?BCCDEJ on turn 1.
2. Manage tile structure carefully in the midgame to avoid dumping high-equity consonants for minimal returns, as seen on turn 8.
3. Calculate endgame point differentials precisely to avoid leaving crucial points on the board during closing sequences.

## Clock & Time-Trouble Review

Mike fell into time trouble by turn 13, dropping below three minutes with 2:43 remaining on the clock. While no catastrophic blunders were isolated exclusively to this phase, maintaining better time hygiene earlier in the game prevents compressed decision-making during critical pre-endgame transitions.

## Turn-by-Turn Coaching Notes

### Turn 1 (`?BCCDEJ` — Early, Bag: 80)

- **Played:** `(exch BCCJ)` (0, lv `?DE`) — Macondo: ❌ Large (10.6%, -23.8 eq) | MAGPIE: ❌ Large (11.8%)
- **Optimal:** `8A BED(WARMER)` (51, lv `?CCJ`)
- **Coaching:** Exchanging BCCJ leaving ?DE is heavily penalized by both engines, which strongly prefer the 51-point opening play 8A BED(WARMER).

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8A BED(WARMER)</code> (51) | Rack: <code>?BCCDEJ</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8A BED(WARMER)](./boards/turn-01-8A-BEDWARMER.svg)

</details>

### Turn 2 (`?DEEEEE` — Early, Bag: 77)

- **Played:** `10B DEE` (19, lv `?EEE`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.0%, +0.6 eq)
- **Optimal (Macondo):** `10B DEE` (19, lv `?EEE`)
- **Optimal (MAGPIE):** `(exch EEEE)` (0, lv `?DE`)
- **Coaching:** Macondo views 10B DEE as optimal, whereas MAGPIE prefers exchanging the four E's for +0.6 equity.

<details>
<summary>Boards on Turn 2 — Macondo: <code>10B DEE</code> (19) | MAGPIE: <code>(exch EEEE)</code> (0) | Rack: <code>?DEEEEE</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `10B DEE` (19)

![Turn 2 Board (Macondo): 10B DEE](./boards/turn-02-10B-DEE.svg)

**MAGPIE Optimal:** `(exch EEEE)` (0)

![Turn 2 Board (MAGPIE): (exch EEEE)](./boards/turn-02-exch-EEEE.svg)

</details>

### Turn 3 (`?CEEEIY` — Early, Bag: 70 | Clock: 20:56)

- **Played:** `12C EYE` (40, lv `?CEI`) — Macondo: 🟠 Medium (5.7%, -11.4 eq) | MAGPIE: 🟡 Small (2.2%, -5.5 eq)
- **Optimal:** `H1 EYEpIEC(E)` (86)
- **Coaching:** Playing 12C EYE scores 40, but both engines agree H1 EYEpIEC(E) for 86 was far superior.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>H1 EYEpIEC(E)</code> (86) | Rack: <code>?CEEEIY</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: H1 EYEpIEC(E)](./boards/turn-03-H1-EYEpIECE.svg)

</details>

### Turn 4 (`?CDEIIQ` — Early, Bag: 62)

- **Played:** `13G Q(A)ID` (25, lv `?CEI`) — ✅ Optimal
- **Optimal:** `13G Q(A)ID` (25, lv `?CEI`)
- **Coaching:** Both engines validate 13G Q(A)ID as the clean, optimal handling of the Q.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>13G Q(A)ID</code> (25) | Rack: <code>?CDEIIQ</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 13G Q(A)ID](./boards/turn-04-13G-QAID.svg)

</details>

### Turn 5 (`?ACEEIO` — Early, Bag: 55)

- **Played:** `15E COA(T)I` (7, lv `?EE`) — Macondo: 🟠 Medium (6.3%, -11.3 eq) | MAGPIE: 🟠 Medium (5.9%)
- **Optimal:** `14E COI(R)` (19, lv `?AEE`)
- **Coaching:** Both engines flag 15E COA(T)I as a medium mistake, preferring 14E COI(R) to preserve better vowel balance.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>14E COI(R)</code> (19) | Rack: <code>?ACEEIO</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 14E COI(R)](./boards/turn-05-14E-COIR.svg)

</details>

### Turn 6 (`?AAAEET` — Middle, Bag: 46)

- **Played:** `L4 EAT` (19, lv `?AAE`) — Macondo: 🟡 Small (0.8%, -1.5 eq) | MAGPIE: 🟡 Small (1.7%, -3.5 eq)
- **Optimal:** `L4 AA` (15, lv `?AEET`)
- **Coaching:** Both engines mark L4 EAT as a slight inaccuracy compared to L4 AA.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>L4 AA</code> (15) | Rack: <code>?AAAEET</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: L4 AA](./boards/turn-06-L4-AA.svg)

</details>

### Turn 7 (`?AAEILO` — Middle, Bag: 41 | Clock: 11:58)

- **Played:** `3F AEOLIAn` (61) — ✅ Optimal
- **Optimal:** `3F AEOLIAn` (61)
- **Coaching:** Both engines concur that playing out the bingo 3F AEOLIAn is fully optimal.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>3F AEOLIAn</code> (61) | Rack: <code>?AAEILO</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 3F AEOLIAn](./boards/turn-07-3F-AEOLIAn.svg)

</details>

### Turn 8 (`AABENOU` — Middle, Bag: 34)

- **Played:** `H1 AE(O)N` (15, lv `ABOU`) — Macondo: ❌ Large (8.4%, -13.4 eq) | MAGPIE: ❌ Large (7.5%)
- **Optimal:** `2F BANE` (28, lv `AOU`)
- **Coaching:** Both engines penalize H1 AE(O)N heavily as a large mistake, identifying 2F BANE as the correct structural play.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>2F BANE</code> (28) | Rack: <code>AABENOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 2F BANE](./boards/turn-08-2F-BANE.svg)

</details>

### Turn 9 (`?ABEJOU` — Middle, Bag: 29 | Clock: 8:25)

- **Played:** `J6 JO` (53, lv `?ABEU`) — ✅ Optimal
- **Optimal:** `J6 JO` (53, lv `?ABEU`)
- **Coaching:** Both engines agree that 6J JO is the correct, optimal use of the J.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>J6 JO</code> (53) | Rack: <code>?ABEJOU</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: J6 JO](./boards/turn-09-J6-JO.svg)

</details>

### Turn 10 (`?ABEHUW` — Middle, Bag: 25)

- **Played:** `2J HA` (28, lv `?BEUW`) — Macondo: 🟠 Medium (3.7%, -11.2 eq) | MAGPIE: 🟠 Medium (3.3%)
- **Optimal:** `4D HUB` (24, lv `?AEW`)
- **Coaching:** Both engines categorize 2J HA as a medium error, preferring 4D HUB for better leave and board interaction.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>4D HUB</code> (24) | Rack: <code>?ABEHUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: 4D HUB](./boards/turn-10-4D-HUB.svg)

</details>

### Turn 11 (`?BEEUWX` — Middle, Bag: 23)

- **Played:** `13B EX` (36, lv `?BEUW`) — Macondo: 🟡 Small (1.4%, -17.6 eq) | MAGPIE: 🟡 Small (0.9%)
- **Optimal (Macondo):** `4D WEB` (24, lv `?EUX`)
- **Optimal (MAGPIE):** `1K BEaUX` (47, lv `EW`)
- **Coaching:** Macondo prefers 4D WEB while MAGPIE prefers 1K BEaUX, though both engines agree 13B EX is a minor inaccuracy.

<details>
<summary>Boards on Turn 11 — Macondo: <code>4D WEB</code> (24) | MAGPIE: <code>1K BEaUX</code> (47) | Rack: <code>?BEEUWX</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `4D WEB` (24)

![Turn 11 Board (Macondo): 4D WEB](./boards/turn-11-4D-WEB.svg)

**MAGPIE Optimal:** `1K BEaUX` (47)

![Turn 11 Board (MAGPIE): 1K BEaUX](./boards/turn-11-1K-BEaUX.svg)

</details>

### Turn 12 (`?BENSUW` — Middle, Bag: 17 | Clock: 3:56)

- **Played:** `B13 (E)W` (20, lv `?BENSU`) — ✅ Optimal
- **Optimal:** `14A (A)W` (20, lv `?BENSU`)
- **Coaching:** Both engines rate the tracking play B13 (E)W as optimal.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>14A (A)W</code> (20) | Rack: <code>?BENSUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 14A (A)W](./boards/turn-12-14A-AW.svg)

</details>

### Turn 13 (`?BENSUY` — Middle, Bag: 12 | Clock: ⏱️ 2:43)

- **Played:** `M12 YE` (23, lv `?BNSU`) — Macondo: 🟡 Small (0.2%, -10.5 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `F2 (FAN)NY` (19, lv `?BESU`)
- **Coaching:** MAGPIE rates M12 YE as optimal while Macondo registers a tiny loss, with both noting F2 (FAN)NY as an alternative.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>F2 (FAN)NY</code> (19) | Rack: <code>?BENSUY</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: F2 (FAN)NY](./boards/turn-13-F2-FANNY.svg)

</details>

### Turn 14 (`?BGNRSU` — EarlyPE, Bag: 6)

- **Played:** `1K BURGS` (32, lv `?N`) — ✅ Optimal
- **Optimal (Macondo):** `1K BRUNG` (32, lv `?S`)
- **Optimal (MAGPIE):** `1K BURGS` (32, lv `?N`)
- **Coaching:** MAGPIE and Macondo diverge slightly on optimal leave preference between 1K BURGS and 1K BRUNG, but both score the play evenly.

<details>
<summary>Boards on Turn 14 — Macondo: <code>1K BRUNG</code> (32) | MAGPIE: <code>1K BURGS</code> (32) | Rack: <code>?BGNRSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

**Macondo Optimal:** `1K BRUNG` (32)

![Turn 14 Board (Macondo): 1K BRUNG](./boards/turn-14-1K-BRUNG.svg)

**MAGPIE Optimal:** `1K BURGS` (32)

![Turn 14 Board (MAGPIE): 1K BURGS](./boards/turn-14-1K-BURGS.svg)

</details>

### Turn 15 (`?DGNOTV` — Endgame, Bag: 0)

- **Played:** `14K DONG` (18, lv `?TV`) — ✅ Optimal
- **Optimal:** `14K DONG` (18, lv `?TV`)
- **Coaching:** Both engines agree 14K DONG is the optimal endgame deployment.

<details>
<summary>Board on Turn 15 — Optimal (Macondo & MAGPIE): <code>14K DONG</code> (18) | Rack: <code>?DGNOTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-15-position.svg)

![Turn 15 Board: 14K DONG](./boards/turn-15-14K-DONG.svg)

</details>

### Turn 16 (`?TV` — Endgame, Bag: 0)

- **Played:** `H7 V(E)T` (6, lv `?`) — Macondo: 🟠 Medium (+14 pts) | MAGPIE: 🟡 Suboptimal (+14 pts, -14.0 eq)
- **Optimal (Macondo):** `O13 TaV` (21)
- **Optimal (MAGPIE):** `O13 VaT` (21)
- **Coaching:** Both engines flag H7 V(E)T as sub-optimal, noting that O13 TaV or VaT secures 15 more points.

<details>
<summary>Boards on Turn 16 — Macondo: <code>O13 TaV</code> (21) | MAGPIE: <code>O13 VaT</code> (21) | Rack: <code>?TV</code></summary>

[Shareable position (no moves shown)](./boards/turn-16-position.svg)

**Macondo Optimal:** `O13 TaV` (21)

![Turn 16 Board (Macondo): O13 TaV](./boards/turn-16-O13-TaV.svg)

**MAGPIE Optimal:** `O13 VaT` (21)

![Turn 16 Board (MAGPIE): O13 VaT](./boards/turn-16-O13-VaT.svg)

</details>

### Turn 17 (`?` — Endgame, Bag: 0)

- **Played:** `6J (JET)e` (10) — Macondo: 🟡 Small (+1 pts) | MAGPIE: 🟡 Suboptimal (+1 pts, -1.0 eq)
- **Optimal:** `5K (ZA)g` (11)
- **Coaching:** Both engines identify 6J (JET)e as slightly sub-optimal compared to 5K (ZA)g in the closing outplay.

<details>
<summary>Board on Turn 17 — Optimal (Macondo & MAGPIE): <code>5K (ZA)g</code> (11) | Rack: <code>?</code></summary>

[Shareable position (no moves shown)](./boards/turn-17-position.svg)

![Turn 17 Board: 5K (ZA)g](./boards/turn-17-5K-ZAg.svg)

</details>
