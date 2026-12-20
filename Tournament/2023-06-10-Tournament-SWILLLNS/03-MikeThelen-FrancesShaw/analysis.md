# Scrabble Game Analysis: Mike Thelen vs. Frances Shaw

- **Final Score:** Mike Thelen 367 – Frances Shaw 482
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 14 | 3 | 2.0% | 4/6/1 | 4.80 | 1575 | 1 |
| MAGPIE | MikeThelen | 14 | 3 | 2.1% | 5/4/0 | 3.00 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `AEIMOTW` | `8G MOW` (16, lv `AEIT`) | 🟠 Medium: `8H MIAOW` (28, 4.7%) | 🟠 Medium: `8D MIAOW` (26, 4.3%) | 23:53 |
| 2 | Early (79) | `ABEEIIT` | `6I TIBIAE` (18, lv `E`) | 🟠 Medium: `9G ABET` (29, 3.3%) | 🟡 Small: `9G ABET` (29, 1.9%) | 21:53 |
| 3 | Early (69) | `AEEJNUU` | `J8 EAU` (15, lv `EJNU`) | 🟠 Medium: `L1 JANE` (42, 4.5%) | 🟠 Medium: `L1 JANE` (42, 5.7%) | - |
| 4 | Early (59) | `EFGJNSU` | `L2 JUG` (28, lv `EFNS`) | 🟠 Medium: `13I JEF(E)S` (46, 3.0%) | 🟡 Small: `13I JEF(E)S` (46, 2.3%) | 18:05 |
| 5 | Early (54) | `CEFGNNS` | `(exch FCNG)` (0) | 🟠 Medium: `N2 FENC(E)` (20, 3.1%) | 🟡 Small: `N2 FENC(E)` (20, 2.6%) | 14:09 |
| 6 | Early (51) | `BEINRST` | `H7 (YO)B` (8, lv `EINRST`) | 🟡 Small: `15H BRIN` (31, 2.8%) | 🟠 Medium: `15H BRIN` (31, 4.9%) | - |
| 7 | Middle (48) | `DEINRST` | `5C TINDERS` (73) | ✅ Optimal | ✅ Optimal | - |
| 8 | Middle (34) | `AILNNOV` | `8A VOL(T)` (21, lv `AINN`) | 🟡 Small: `15H VAIN` (34, 0.8%) | 🟡 Small: `15H VAIN` (34, 1.1%) | 8:20 |
| 9 | Middle (24) | `AEINNNZ` | `15G NAZI` (50, lv `ENN`) | 🟡 Small: `F1 INNE(D)` (8, 0.7%) | 🟡 Small: `F1 INNE(D)` (8, 1.7%) | - |
| 10 | Middle (16) | `AEEGNNX` | `M6 (A)X` (17, lv `AEEGNN`) | ❌ Large: `F10 GEAN` (28, 0.1%) | 🟠 Medium: `12L (V)ANE` (8, 4.4%) | 3:46 |
| 11 | Middle (12) | `AEEGNNW` | `H1 WAGE(R)` (30, lv `ENN`) | ✅ Optimal | ✅ Optimal (`H1 NEWE(R)`, 27) | - |
| 12 | EarlyPE (5) | `?EEINNR` | `12H REIN(V)ENt` (61) | 🟡 Small: `12E (PE)IN` (7, 1.4%) | 🟡 Suboptimal: `9L (T)INE` (5, 0.1%) | - |
| 13 | Endgame (0) | `CIOTU` | `12B COU(PE)` (18, lv `IT`) | 🟠 Medium: `N10 CU(N)IT` (26, +11 pts) | 🟡 Suboptimal: `N10 CU(N)IT` (26, +11 pts) | ⏱️ 1:45 |
| 14 | Endgame (0) | `IT` | `J2 (H)IT` (10) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost to Frances Shaw 367-482 in a game featuring multiple medium and large engine-flagged inaccuracies. Macondo assessed an average win loss of 2.0% with a mistake index of 4.80, while MAGPIE recorded a 2.1% loss with a mistake index of 3.00. The player struggled with power-tile handling and board control early, compounding scoring deficits before reaching the endgame.

## Key Mistake Patterns & Top Takeaways

1. Manage power tiles and consonant distribution more effectively rather than dumping them for low scores; early moves like 8G MOW sacrificed significant equity compared to optimal bingo setups.
2. Pay close attention to board geometry and opening lanes, as failing to contest key scoring areas allowed the opponent to pull away.
3. Monitor the clock carefully during the middle game and pre-endgame phases to avoid rushing complex rack evaluations under time pressure.

## Clock & Time-Trouble Review

Clock management deteriorated as the game progressed, culminating in time trouble with 1:45 remaining by turn 13. The pressure of operating under three minutes directly contributed to suboptimal point conversions in the late phase.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AEIMOTW` — Early, Bag: 86 | Clock: 23:53)

- **Played:** `8G MOW` (16, lv `AEIT`) — Macondo: 🟠 Medium (4.7%, -11.1 eq) | MAGPIE: 🟠 Medium (4.3%)
- **Optimal (Macondo):** `8H MIAOW` (28, lv `ET`)
- **Optimal (MAGPIE):** `8D MIAOW` (26, lv `ET`)
- **Coaching:** Playing 8G MOW left AEIT while missing the higher-scoring 8H MIAOW / 8D MIAOW, registering a medium-severity equity drop.

<details>
<summary>Boards on Turn 1 — Macondo: <code>8H MIAOW</code> (28) | MAGPIE: <code>8D MIAOW</code> (26) | Rack: <code>AEIMOTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `8H MIAOW` (28)

![Turn 1 Board (Macondo): 8H MIAOW](./boards/turn-01-8H-MIAOW.svg)

**MAGPIE Optimal:** `8D MIAOW` (26)

![Turn 1 Board (MAGPIE): 8D MIAOW](./boards/turn-01-8D-MIAOW.svg)

</details>

### Turn 2 (`ABEEIIT` — Early, Bag: 79 | Clock: 21:53)

- **Played:** `6I TIBIAE` (18, lv `E`) — Macondo: 🟠 Medium (3.3%, -7.9 eq) | MAGPIE: 🟡 Small (1.9%, -4.7 eq)
- **Optimal:** `9G ABET` (29, lv `EII`)
- **Coaching:** 6I TIBIAE scored 18 while both engines preferred 9G ABET for better board positioning and leave preservation, marking a medium-to-small inaccuracy.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>9G ABET</code> (29) | Rack: <code>ABEEIIT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 9G ABET](./boards/turn-02-9G-ABET.svg)

</details>

### Turn 3 (`AEEJNUU` — Early, Bag: 69)

- **Played:** `J8 EAU` (15, lv `EJNU`) — Macondo: 🟠 Medium (4.5%, -9.2 eq) | MAGPIE: 🟠 Medium (5.7%, -12.2 eq)
- **Optimal:** `L1 JANE` (42, lv `EUU`)
- **Coaching:** J8 EAU failed to capture the board tempo available at L1 JANE, resulting in a medium-severity loss.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>L1 JANE</code> (42) | Rack: <code>AEEJNUU</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: L1 JANE](./boards/turn-03-L1-JANE.svg)

</details>

### Turn 4 (`EFGJNSU` — Early, Bag: 59 | Clock: 18:05)

- **Played:** `L2 JUG` (28, lv `EFNS`) — Macondo: 🟠 Medium (3.0%, -6.6 eq) | MAGPIE: 🟡 Small (2.3%, -6.2 eq)
- **Optimal:** `13I JEF(E)S` (46, lv `GNU`)
- **Coaching:** L2 JUG missed the stronger 13I JEF(E)S conversion, costing valuable points and leaving a suboptimal configuration.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>13I JEF(E)S</code> (46) | Rack: <code>EFGJNSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 13I JEF(E)S](./boards/turn-04-13I-JEFES.svg)

</details>

### Turn 5 (`CEFGNNS` — Early, Bag: 54 | Clock: 14:09)

- **Played:** `(exch FCNG)` (0) — Macondo: 🟠 Medium (3.1%) | MAGPIE: 🟡 Small (2.6%)
- **Optimal:** `N2 FENC(E)` (20, lv `GNS`)
- **Coaching:** Exchanging FCNG discarded four tiles instead of playing N2 FENC(E), registering a medium-to-small accuracy penalty.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>N2 FENC(E)</code> (20) | Rack: <code>CEFGNNS</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: N2 FENC(E)](./boards/turn-05-N2-FENCE.svg)

</details>

### Turn 6 (`BEINRST` — Early, Bag: 51)

- **Played:** `H7 (YO)B` (8, lv `EINRST`) — Macondo: 🟡 Small (2.8%, -9.4 eq) | MAGPIE: 🟠 Medium (4.9%)
- **Optimal:** `15H BRIN` (31, lv `EST`)
- **Coaching:** H7 (YO)B yielded a meager 8 points where 15H BRIN was the clear engine choice for scoring and leave equity.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>15H BRIN</code> (31) | Rack: <code>BEINRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 15H BRIN](./boards/turn-06-15H-BRIN.svg)

</details>

### Turn 7 (`DEINRST` — Middle, Bag: 48)

- **Played:** `5C TINDERS` (73) — ✅ Optimal
- **Optimal:** `5C TINDERS` (73)
- **Coaching:** 5C TINDERS was played perfectly, matching the optimal engine line for 73 points and an empty leave.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>5C TINDERS</code> (73) | Rack: <code>DEINRST</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 5C TINDERS](./boards/turn-07-5C-TINDERS.svg)

</details>

### Turn 8 (`AILNNOV` — Middle, Bag: 34 | Clock: 8:20)

- **Played:** `8A VOL(T)` (21, lv `AINN`) — Macondo: 🟡 Small (0.8%, -11.1 eq) | MAGPIE: 🟡 Small (1.1%, -9.8 eq)
- **Optimal:** `15H VAIN` (34, lv `LNO`)
- **Coaching:** 8A VOL(T) secured 21 points, though both engines slightly preferred 15H VAIN for better balance.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>15H VAIN</code> (34) | Rack: <code>AILNNOV</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 15H VAIN](./boards/turn-08-15H-VAIN.svg)

</details>

### Turn 9 (`AEINNNZ` — Middle, Bag: 24)

- **Played:** `15G NAZI` (50, lv `ENN`) — Macondo: 🟡 Small (0.7%, +28.1 eq) | MAGPIE: 🟡 Small (1.7%, +26.5 eq)
- **Optimal:** `F1 INNE(D)` (8, lv `ANZ`)
- **Coaching:** 15G NAZI scored 50 points effectively in the late-middle game, judged as a minor inaccuracy by both engines.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>F1 INNE(D)</code> (8) | Rack: <code>AEINNNZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: F1 INNE(D)](./boards/turn-09-F1-INNED.svg)

</details>

### Turn 10 (`AEEGNNX` — Middle, Bag: 16 | Clock: 3:46)

- **Played:** `M6 (A)X` (17, lv `AEEGNN`) — Macondo: ❌ Large (0.1%, -39.1 eq) | MAGPIE: 🟠 Medium (4.4%)
- **Optimal (Macondo):** `F10 GEAN` (28, lv `ENX`)
- **Optimal (MAGPIE):** `12L (V)ANE` (8, lv `EGNX`)
- **Coaching:** M6 (A)X disregarded the large equity lead of F10 GEAN, flagged as a large mistake by Macondo and medium by MAGPIE while operating under 4 minutes on the clock.

<details>
<summary>Boards on Turn 10 — Macondo: <code>F10 GEAN</code> (28) | MAGPIE: <code>12L (V)ANE</code> (8) | Rack: <code>AEEGNNX</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `F10 GEAN` (28)

![Turn 10 Board (Macondo): F10 GEAN](./boards/turn-10-F10-GEAN.svg)

**MAGPIE Optimal:** `12L (V)ANE` (8)

![Turn 10 Board (MAGPIE): 12L (V)ANE](./boards/turn-10-12L-VANE.svg)

</details>

### Turn 11 (`AEEGNNW` — Middle, Bag: 12)

- **Played:** `H1 WAGE(R)` (30, lv `ENN`) — ✅ Optimal
- **Optimal (Macondo):** `H1 WAGE(R)` (30, lv `ENN`)
- **Optimal (MAGPIE):** `H1 NEWE(R)` (27, lv `AGN`)
- **Coaching:** H1 WAGE(R) was played optimally for 30 points, matching Macondo's top choice.

<details>
<summary>Boards on Turn 11 — Macondo: <code>H1 WAGE(R)</code> (30) | MAGPIE: <code>H1 NEWE(R)</code> (27) | Rack: <code>AEEGNNW</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `H1 WAGE(R)` (30)

![Turn 11 Board (Macondo): H1 WAGE(R)](./boards/turn-11-H1-WAGER.svg)

**MAGPIE Optimal:** `H1 NEWE(R)` (27)

![Turn 11 Board (MAGPIE): H1 NEWE(R)](./boards/turn-11-H1-NEWER.svg)

</details>

### Turn 12 (`?EEINNR` — EarlyPE, Bag: 5)

- **Played:** `12H REIN(V)ENt` (61) — Macondo: 🟡 Small (1.4%, -14.3 eq) | MAGPIE: 🟡 Suboptimal (0.1%)
- **Optimal (Macondo):** `12E (PE)IN` (7, lv `?EENR`)
- **Optimal (MAGPIE):** `9L (T)INE` (5, lv `?ENR`)
- **Coaching:** 12H REIN(V)ENt scored 61 points in the pre-endgame, diverging slightly from engine equity preferences but cashing in heavily.

<details>
<summary>Boards on Turn 12 — Macondo: <code>12E (PE)IN</code> (7) | MAGPIE: <code>9L (T)INE</code> (5) | Rack: <code>?EEINNR</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `12E (PE)IN` (7)

![Turn 12 Board (Macondo): 12E (PE)IN](./boards/turn-12-12E-PEIN.svg)

**MAGPIE Optimal:** `9L (T)INE` (5)

![Turn 12 Board (MAGPIE): 9L (T)INE](./boards/turn-12-9L-TINE.svg)

</details>

### Turn 13 (`CIOTU` — Endgame, Bag: 0 | Clock: ⏱️ 1:45)

- **Played:** `12B COU(PE)` (18, lv `IT`) — Macondo: 🟠 Medium (+11 pts) | MAGPIE: 🟡 Suboptimal (+11 pts, -11.0 eq)
- **Optimal:** `N10 CU(N)IT` (26, lv `O`)
- **Coaching:** 12B COU(PE) was played under time pressure (1:45 remaining), missing the optimal N10 CU(N)IT by 11 points.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>N10 CU(N)IT</code> (26) | Rack: <code>CIOTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: N10 CU(N)IT](./boards/turn-13-N10-CUNIT.svg)

</details>

### Turn 14 (`IT` — Endgame, Bag: 0)

- **Played:** `J2 (H)IT` (10) — ✅ Optimal
- **Optimal:** `J2 (H)IT` (10)
- **Coaching:** J2 (H)IT closed out the game perfectly as the optimal and only sensible endgame play.

<details>
<summary>Board on Turn 14 — Optimal (Macondo & MAGPIE): <code>J2 (H)IT</code> (10) | Rack: <code>IT</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

![Turn 14 Board: J2 (H)IT](./boards/turn-14-J2-HIT.svg)

</details>
