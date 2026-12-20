# Scrabble Game Analysis: Andy Hoang vs. Mike Thelen

- **Final Score:** Andy Hoang 391 – Mike Thelen 291
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 14 | 5 | 3.8% | 4/1/4 | 5.30 | 1512 | 0 |
| MAGPIE | MikeThelen | 14 | 5 | 4.6% | 3/0/3 | 3.60 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (81) | `DOOPRRV` | `9F PROD` (20, lv `ORV`) | ✅ Optimal | ✅ Optimal | 22:32 |
| 2 | Early (74) | `EHORSVV` | `11E HOVER` (31, lv `SV`) | ✅ Optimal | ✅ Optimal | 21:32 |
| 3 | Early (62) | `AAESTVZ` | `O8 ZETAS` (55, lv `AV`) | ✅ Optimal | ✅ Optimal | 19:09 |
| 4 | Early (54) | `AGIIMVY` | `12C GAMY` (32, lv `IIV`) | 🟡 Small: `12A VIGIA` (31, 1.2%) | 🟡 Small: `12A VIGIA` (31, 1.0%) | - |
| 5 | Middle (46) | `IIIIRTV` | `(exch VIIIIT)` (0) | ✅ Optimal (`(exch IIIV)`, 0) | 🟡 Suboptimal: `(exch IIIIV)` (0, 0.0%) | - |
| 6 | Middle (44) | `ABEEQRW` | `8K WARE(Z)` (18, lv `BEQ`) | 🟡 Small: `M7 BREW` (19, 1.3%) | 🟡 Suboptimal: `M6 WEBER` (15, 0.4%) | 14:07 |
| 7 | Middle (37) | `BEKNQRW` | `6L BREW` (16, lv `KNQ`) | 🟡 Small: `K5 BR(OW)N` (20, 1.7%) | 🟡 Small: `K5 BR(OW)N` (20, 1.7%) | - |
| 8 | Middle (31) | `AIKNQTU` | `4J QUAINT` (42, lv `K`) | ✅ Optimal | ✅ Optimal | 9:39 |
| 9 | Middle (23) | `EFIKNTT` | `D6 TI(F)F` (10, lv `EKNT`) | ❌ Large: `7C KIEF` (31, 14.0%) | ❌ Large: `7C KIEF` (31, 14.6%) | 6:41 |
| 10 | Middle (17) | `DEKNNST` | `6F DENT` (16, lv `KNS`) | 🟡 Small: `F4 N(I)T` (5, 0.3%) | 🟡 Small: `F3 KN(I)T` (10, 2.3%) | 5:23 |
| 11 | Middle (12) | `BKNNSTV` | `(exch BKVN)` (0) | 🟠 Medium: `(exch BNNTV)` (0, 5.0%) | ✅ Optimal (`(exch BKNV)`, 0) | - |
| 12 | Middle (11) | `EILNSTT` | `H1 LISTE(N)` (21, lv `NT`) | ❌ Large: `K3 T(UN)` (3, 7.2%) | ❌ Large: `H4 IN(N)` (4, 19.8%) | 3:29 |
| 13 | EarlyPE (5) | `CIIKNTV` | `2F KN(I)T` (20, lv `CIIV`) | ❌ Large: `2E VIN(I)C` (14, 18.4%) | ❌ Large: `2G N(I)CK` (22, 24.1%) | - |
| 14 | Endgame (0) | `BCEIIJV` | `E3 JE(E)` (10, lv `BCIIV`) | ❌ Large: `10M J(ET)` (10, +74 pts) | 🟡 Suboptimal: `10M J(ET)` (10, +74 pts) | ⏱️ 0:47 |

---

## High-Level Summary

Mike Thelen defeated Andy Hoang 391-291, but the underlying evaluation data reveals significant conversion and tactical errors. Macondo recorded a 5.30 mistake index with 4 small, 1 medium, and 4 large errors, while MAGPIE noted an average win loss of 4.6%. The contest turned on multiple inaccuracies in rack management and endgame tile-tracking, compounded by severe time pressure.

## Key Mistake Patterns & Top Takeaways

1. Manage tile dumps more carefully in the pre-endgame; heavy exchanges like discarding four tiles on turn 11 leave the rack structurally compromised.
2. Prioritize scoring and board control over defensive under-scoring, particularly when holding power tiles late in the game.
3. Monitor the clock to avoid collapsing in the endgame, where severe time trouble directly contributes to large valuation losses.

## Clock & Time-Trouble Review

The player entered serious time trouble below three minutes by turn 12 (3:29 remaining) and dropped to 0:47 by turn 14. This clock pressure correlated directly with large valuation errors in the final turns.

## Turn-by-Turn Coaching Notes

### Turn 1 (`DOOPRRV` — Early, Bag: 81 | Clock: 22:32)

- **Played:** `9F PROD` (20, lv `ORV`) — ✅ Optimal
- **Optimal:** `9F PROD` (20, lv `ORV`)
- **Coaching:** Both engines agree that 9F PROD is the optimal play, maintaining a clean ORV leave.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>9F PROD</code> (20) | Rack: <code>DOOPRRV</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 9F PROD](./boards/turn-01-9F-PROD.svg)

</details>

### Turn 2 (`EHORSVV` — Early, Bag: 74 | Clock: 21:32)

- **Played:** `11E HOVER` (31, lv `SV`) — ✅ Optimal
- **Optimal:** `11E HOVER` (31, lv `SV`)
- **Coaching:** 11E HOVER is unanimously approved by both engines, securing solid scoring while retaining an SV leave.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>11E HOVER</code> (31) | Rack: <code>EHORSVV</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 11E HOVER](./boards/turn-02-11E-HOVER.svg)

</details>

### Turn 3 (`AAESTVZ` — Early, Bag: 62 | Clock: 19:09)

- **Played:** `O8 ZETAS` (55, lv `AV`) — ✅ Optimal
- **Optimal:** `O8 ZETAS` (55, lv `AV`)
- **Coaching:** O8 ZETAS is the clear optimal choice for 55 points, leaving an AV balanced structure.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>O8 ZETAS</code> (55) | Rack: <code>AAESTVZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: O8 ZETAS](./boards/turn-03-O8-ZETAS.svg)

</details>

### Turn 4 (`AGIIMVY` — Early, Bag: 54)

- **Played:** `12C GAMY` (32, lv `IIV`) — Macondo: 🟡 Small (1.2%, -3.2 eq) | MAGPIE: 🟡 Small (1.0%, -3.9 eq)
- **Optimal:** `12A VIGIA` (31, lv `MY`)
- **Coaching:** 12C GAMY is a minor inaccuracy compared to 12A VIGIA, but both engines rate the loss as minimal.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>12A VIGIA</code> (31) | Rack: <code>AGIIMVY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 12A VIGIA](./boards/turn-04-12A-VIGIA.svg)

</details>

### Turn 5 (`IIIIRTV` — Middle, Bag: 46)

- **Played:** `(exch VIIIIT)` (0) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.0%)
- **Optimal (Macondo):** `(exch IIIV)` (0, lv `IRT`)
- **Optimal (MAGPIE):** `(exch IIIIV)` (0, lv `RT`)
- **Coaching:** Macondo rates the four-tile exchange as optimal, while MAGPIE slightly prefers retaining RT over IT.

<details>
<summary>Boards on Turn 5 — Macondo: <code>(exch IIIV)</code> (0) | MAGPIE: <code>(exch IIIIV)</code> (0) | Rack: <code>IIIIRTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `(exch IIIV)` (0)

![Turn 5 Board (Macondo): (exch IIIV)](./boards/turn-05-exch-IIIV.svg)

**MAGPIE Optimal:** `(exch IIIIV)` (0)

![Turn 5 Board (MAGPIE): (exch IIIIV)](./boards/turn-05-exch-IIIIV.svg)

</details>

### Turn 6 (`ABEEQRW` — Middle, Bag: 44 | Clock: 14:07)

- **Played:** `8K WARE(Z)` (18, lv `BEQ`) — Macondo: 🟡 Small (1.3%, -2.6 eq) | MAGPIE: 🟡 Suboptimal (0.4%, -2.5 eq)
- **Optimal (Macondo):** `M7 BREW` (19, lv `AEQ`)
- **Optimal (MAGPIE):** `M6 WEBER` (15, lv `AQ`)
- **Coaching:** 8K WARE(Z) is a slight divergence from Macondo's preferred M7 BREW and MAGPIE's M6 WEBER, resulting in a minor loss.

<details>
<summary>Boards on Turn 6 — Macondo: <code>M7 BREW</code> (19) | MAGPIE: <code>M6 WEBER</code> (15) | Rack: <code>ABEEQRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `M7 BREW` (19)

![Turn 6 Board (Macondo): M7 BREW](./boards/turn-06-M7-BREW.svg)

**MAGPIE Optimal:** `M6 WEBER` (15)

![Turn 6 Board (MAGPIE): M6 WEBER](./boards/turn-06-M6-WEBER.svg)

</details>

### Turn 7 (`BEKNQRW` — Middle, Bag: 37)

- **Played:** `6L BREW` (16, lv `KNQ`) — Macondo: 🟡 Small (1.7%, -3.7 eq) | MAGPIE: 🟡 Small (1.7%, -4.0 eq)
- **Optimal:** `K5 BR(OW)N` (20, lv `EKQW`)
- **Coaching:** Both engines agree that 6L BREW is a small mistake, preferring K5 BR(OW)N for better board positioning.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>K5 BR(OW)N</code> (20) | Rack: <code>BEKNQRW</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: K5 BR(OW)N](./boards/turn-07-K5-BROWN.svg)

</details>

### Turn 8 (`AIKNQTU` — Middle, Bag: 31 | Clock: 9:39)

- **Played:** `4J QUAINT` (42, lv `K`) — ✅ Optimal
- **Optimal:** `4J QUAINT` (42, lv `K`)
- **Coaching:** 4J QUAINT is the optimal use of the Q, scoring 42 points and leaving a single K.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>4J QUAINT</code> (42) | Rack: <code>AIKNQTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 4J QUAINT](./boards/turn-08-4J-QUAINT.svg)

</details>

### Turn 9 (`EFIKNTT` — Middle, Bag: 23 | Clock: 6:41)

- **Played:** `D6 TI(F)F` (10, lv `EKNT`) — Macondo: ❌ Large (14.0%, -25.3 eq) | MAGPIE: ❌ Large (14.6%)
- **Optimal:** `7C KIEF` (31, lv `NTT`)
- **Coaching:** D6 TI(F)F is a severe large mistake, sacrificing substantial equity compared to the optimal 7C KIEF.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>7C KIEF</code> (31) | Rack: <code>EFIKNTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 7C KIEF](./boards/turn-09-7C-KIEF.svg)

</details>

### Turn 10 (`DEKNNST` — Middle, Bag: 17 | Clock: 5:23)

- **Played:** `6F DENT` (16, lv `KNS`) — Macondo: 🟡 Small (0.3%, +1.7 eq) | MAGPIE: 🟡 Small (2.3%, -1.4 eq)
- **Optimal (Macondo):** `F4 N(I)T` (5, lv `DEKNS`)
- **Optimal (MAGPIE):** `F3 KN(I)T` (10, lv `DENS`)
- **Coaching:** 6F DENT is a small error; Macondo and MAGPIE disagree on optimal placement choices like F4 N(I)T or F3 KN(I)T.

<details>
<summary>Boards on Turn 10 — Macondo: <code>F4 N(I)T</code> (5) | MAGPIE: <code>F3 KN(I)T</code> (10) | Rack: <code>DEKNNST</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `F4 N(I)T` (5)

![Turn 10 Board (Macondo): F4 N(I)T](./boards/turn-10-F4-NIT.svg)

**MAGPIE Optimal:** `F3 KN(I)T` (10)

![Turn 10 Board (MAGPIE): F3 KN(I)T](./boards/turn-10-F3-KNIT.svg)

</details>

### Turn 11 (`BKNNSTV` — Middle, Bag: 12)

- **Played:** `(exch BKVN)` (0) — Macondo: 🟠 Medium (5.0%) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `(exch BNNTV)` (0, lv `KS`)
- **Optimal (MAGPIE):** `(exch BKNV)` (0, lv `NST`)
- **Coaching:** MAGPIE rates the exchange as optimal, whereas Macondo flags it as a medium mistake compared to alternative discards.

<details>
<summary>Boards on Turn 11 — Macondo: <code>(exch BNNTV)</code> (0) | MAGPIE: <code>(exch BKNV)</code> (0) | Rack: <code>BKNNSTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `(exch BNNTV)` (0)

![Turn 11 Board (Macondo): (exch BNNTV)](./boards/turn-11-exch-BNNTV.svg)

**MAGPIE Optimal:** `(exch BKNV)` (0)

![Turn 11 Board (MAGPIE): (exch BKNV)](./boards/turn-11-exch-BKNV.svg)

</details>

### Turn 12 (`EILNSTT` — Middle, Bag: 11 | Clock: 3:29)

- **Played:** `H1 LISTE(N)` (21, lv `NT`) — Macondo: ❌ Large (7.2%, -10.9 eq) | MAGPIE: ❌ Large (19.8%)
- **Optimal (Macondo):** `K3 T(UN)` (3, lv `EILNST`)
- **Optimal (MAGPIE):** `H4 IN(N)` (4, lv `ELSTT`)
- **Coaching:** H1 LISTE(N) is classified as a large mistake by both engines, missing superior positional alternatives under time pressure.

<details>
<summary>Boards on Turn 12 — Macondo: <code>K3 T(UN)</code> (3) | MAGPIE: <code>H4 IN(N)</code> (4) | Rack: <code>EILNSTT</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `K3 T(UN)` (3)

![Turn 12 Board (Macondo): K3 T(UN)](./boards/turn-12-K3-TUN.svg)

**MAGPIE Optimal:** `H4 IN(N)` (4)

![Turn 12 Board (MAGPIE): H4 IN(N)](./boards/turn-12-H4-INN.svg)

</details>

### Turn 13 (`CIIKNTV` — EarlyPE, Bag: 5)

- **Played:** `2F KN(I)T` (20, lv `CIIV`) — Macondo: ❌ Large (18.4%, -16.0 eq) | MAGPIE: ❌ Large (24.1%)
- **Optimal (Macondo):** `2E VIN(I)C` (14, lv `IKT`)
- **Optimal (MAGPIE):** `2G N(I)CK` (22, lv `IITV`)
- **Coaching:** 2F KN(I)T is a large error; both engines prefer alternative placements yielding better leave or score equity.

<details>
<summary>Boards on Turn 13 — Macondo: <code>2E VIN(I)C</code> (14) | MAGPIE: <code>2G N(I)CK</code> (22) | Rack: <code>CIIKNTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Macondo Optimal:** `2E VIN(I)C` (14)

![Turn 13 Board (Macondo): 2E VIN(I)C](./boards/turn-13-2E-VINIC.svg)

**MAGPIE Optimal:** `2G N(I)CK` (22)

![Turn 13 Board (MAGPIE): 2G N(I)CK](./boards/turn-13-2G-NICK.svg)

</details>

### Turn 14 (`BCEIIJV` — Endgame, Bag: 0 | Clock: ⏱️ 0:47)

- **Played:** `E3 JE(E)` (10, lv `BCIIV`) — Macondo: ❌ Large (+74 pts) | MAGPIE: 🟡 Suboptimal (+74 pts, -74.0 eq)
- **Optimal:** `10M J(ET)` (10, lv `BCEIIV`)
- **Coaching:** E3 JE(E) misses the optimal endgame continuation at 10M J(ET), incurring a massive valuation loss of 74 points while playing under 47 seconds of clock.

<details>
<summary>Board on Turn 14 — Optimal (Macondo & MAGPIE): <code>10M J(ET)</code> (10) | Rack: <code>BCEIIJV</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

![Turn 14 Board: 10M J(ET)](./boards/turn-14-10M-JET.svg)

</details>
