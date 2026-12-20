# Scrabble Game Analysis: John Karris vs. Mike Thelen

- **Final Score:** John Karris 333 – Mike Thelen 364
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 5 | 4.8% | 4/3/1 | 3.30 | 1750 | 2 |
| MAGPIE | MikeThelen | 13 | 4 | 3.9% | 3/3/2 | 4.10 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (81) | `?ABDRRX` | `F6 DR(I)B` (11, lv `?ARX`) | 🟡 Small: `F7 B(I)RD` (11, 0.3%) | 🟡 Small: `7E AX` (20, 1.3%) | 23:31 |
| 2 | Early (72) | `?AHIRSX` | `D4 HA` (24, lv `?IRSX`) | 🟠 Medium: `4D H(O)AX` (28, 4.7%) | 🟠 Medium: `F3 XI` (20, 5.1%) | 20:32 |
| 3 | Early (64) | `?AIRSXY` | `G3 XI` (36, lv `?ARSY`) | ✅ Optimal | ✅ Optimal | 19:28 |
| 4 | Early (58) | `?AARSVY` | `A1 A(J)AR` (36, lv `?SVY`) | ✅ Optimal | ✅ Optimal | - |
| 5 | Early (52) | `?GHRSVY` | `1C SH` (28, lv `?GRVY`) | ✅ Optimal | 🟡 Small: `B1 H(A)G` (16, 1.8%) | 14:31 |
| 6 | Middle (46) | `?CGNRVY` | `12D (E)NVY` (10, lv `?CGR`) | 🟠 Medium: `10C V(A)C` (8, 4.0%) | 🟠 Medium: `10C V(A)C` (8, 4.7%) | - |
| 7 | Middle (43) | `?CCGORZ` | `10B CZ(A)R` (21, lv `?CGO`) | ✅ Optimal | ✅ Optimal | - |
| 8 | Middle (37) | `?CGIMOQ` | `B10 (C)OMIC` (22, lv `?GQ`) | 🟠 Medium: `4J MOG` (21, 5.7%) | 🟠 Medium: `4J MOC` (23, 6.2%) | 9:43 |
| 9 | Middle (30) | `?EGLOQS` | `13A Q(I)` (11, lv `?EGLOS`) | 🟡 Small: `13A Q(I)S` (24, 1.7%) | 🟡 Small: `13A Q(I)S` (24, 1.1%) | 8:34 |
| 10 | Middle (24) | `?EGGLOS` | `11G bOGGLES` (70) | 🟡 Small: `I8 SLOGGEd` (70, 3.0%) | ❌ Large: `I8 SLOGGEd` (70, 8.5%) | - |
| 11 | Middle (11) | `ADEOPRU` | `14I POURED` (26, lv `A`) | ❌ Large: `K8 POU(L)ARDE` (61, 33.6%) | ❌ Large: `K8 POU(L)ARDE` (61, 22.7%) | 4:02 |
| 12 | Endgame (0) | `ADGISUW` | `N4 DAW` (33, lv `GISU`) | 🟡 Small: `15M WAG` (29, +7 pts) | 🟡 Suboptimal: `15M WAG` (29, +7 pts) | - |
| 13 | Endgame (0) | `GISU` | `A13 (QI)S` (36, lv `GIU`) | ✅ Optimal | ✅ Optimal | ⏱️ 1:56 |

---

## High-Level Summary

Mike Thelen lost a 333-364 game against John Karris in NWL23. Engine analysis reveals multiple medium and large inaccuracies across 13 turns, registering an average win probability loss of 3.9% to 4.8% and a mistake index between 3.30 and 4.10. The game turned on missed scoring opportunities and endgame conversion errors, notably failing to capitalize on higher-scoring board placements.

## Key Mistake Patterns & Top Takeaways

1. Manage the Q carefully by seeking out hooking opportunities or dumping low-scoring single-letter plays like Q(I) only when board access forces it, ensuring better rack coordination.
2. Prioritize high-scoring anagrams and positional extensions (such as POU(L)ARDE over POURED) in the pre-endgame phase to maximize board utilization and prevent opponent counter-play.
3. Maintain precise tile tracking during the endgame to empty the rack efficiently and avoid leaving high-value dead weight like leftover consonants.

## Clock & Time-Trouble Review

Clock usage remained mostly stable through the early and middle game, though time pressure arose near the end with 1:56 remaining on turn 13. The player maintained adequate buffer through the critical middle game, avoiding major time-scramble blunders.

## Turn-by-Turn Coaching Notes

### Turn 1 (`?ABDRRX` — Early, Bag: 81 | Clock: 23:31)

- **Played:** `F6 DR(I)B` (11, lv `?ARX`) — Macondo: 🟡 Small (0.3%, -0.7 eq) | MAGPIE: 🟡 Small (1.3%, -2.7 eq)
- **Optimal (Macondo):** `F7 B(I)RD` (11, lv `?ARX`)
- **Optimal (MAGPIE):** `7E AX` (20, lv `?BDRR`)
- **Coaching:** Played F6 DR(I)B for 11 points, leaving ?ARX. Macondo and MAGPIE prefer slightly different placements like F7 B(I)RD or 7E AX, but both engines agree this is a small opening equity divergence.

<details>
<summary>Boards on Turn 1 — Macondo: <code>F7 B(I)RD</code> (11) | MAGPIE: <code>7E AX</code> (20) | Rack: <code>?ABDRRX</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `F7 B(I)RD` (11)

![Turn 1 Board (Macondo): F7 B(I)RD](./boards/turn-01-F7-BIRD.svg)

**MAGPIE Optimal:** `7E AX` (20)

![Turn 1 Board (MAGPIE): 7E AX](./boards/turn-01-7E-AX.svg)

</details>

### Turn 2 (`?AHIRSX` — Early, Bag: 72 | Clock: 20:32)

- **Played:** `D4 HA` (24, lv `?IRSX`) — Macondo: 🟠 Medium (4.7%, -9.7 eq) | MAGPIE: 🟠 Medium (5.1%)
- **Optimal (Macondo):** `4D H(O)AX` (28, lv `?IRS`)
- **Optimal (MAGPIE):** `F3 XI` (20, lv `?AHRS`)
- **Coaching:** Played D4 HA for 24 points, leaving ?IRSX. Both engines flag this as a medium mistake, preferring 4D H(O)AX or F3 XI for better scoring and board leverage.

<details>
<summary>Boards on Turn 2 — Macondo: <code>4D H(O)AX</code> (28) | MAGPIE: <code>F3 XI</code> (20) | Rack: <code>?AHIRSX</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `4D H(O)AX` (28)

![Turn 2 Board (Macondo): 4D H(O)AX](./boards/turn-02-4D-HOAX.svg)

**MAGPIE Optimal:** `F3 XI` (20)

![Turn 2 Board (MAGPIE): F3 XI](./boards/turn-02-F3-XI.svg)

</details>

### Turn 3 (`?AIRSXY` — Early, Bag: 64 | Clock: 19:28)

- **Played:** `G3 XI` (36, lv `?ARSY`) — ✅ Optimal
- **Optimal:** `G3 XI` (36, lv `?ARSY`)
- **Coaching:** Played G3 XI for 36 points, leaving ?ARSY. Both engines validate this as the exact optimal move.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>G3 XI</code> (36) | Rack: <code>?AIRSXY</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: G3 XI](./boards/turn-03-G3-XI.svg)

</details>

### Turn 4 (`?AARSVY` — Early, Bag: 58)

- **Played:** `A1 A(J)AR` (36, lv `?SVY`) — ✅ Optimal
- **Optimal:** `A1 A(J)AR` (36, lv `?SVY`)
- **Coaching:** Played A1 A(J)AR for 36 points, leaving ?SVY. Both engines confirm this optimal play preserves good leaves while scoring effectively.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>A1 A(J)AR</code> (36) | Rack: <code>?AARSVY</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: A1 A(J)AR](./boards/turn-04-A1-AJAR.svg)

</details>

### Turn 5 (`?GHRSVY` — Early, Bag: 52 | Clock: 14:31)

- **Played:** `1C SH` (28, lv `?GRVY`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.8%, -2.8 eq)
- **Optimal (Macondo):** `1C SH` (28, lv `?GRVY`)
- **Optimal (MAGPIE):** `B1 H(A)G` (16, lv `?RSVY`)
- **Coaching:** Played 1C SH for 28 points, leaving ?GRVY. Macondo rates this optimal, while MAGPIE prefers B1 H(A)G as a minor equity variation.

<details>
<summary>Boards on Turn 5 — Macondo: <code>1C SH</code> (28) | MAGPIE: <code>B1 H(A)G</code> (16) | Rack: <code>?GHRSVY</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

**Macondo Optimal:** `1C SH` (28)

![Turn 5 Board (Macondo): 1C SH](./boards/turn-05-1C-SH.svg)

**MAGPIE Optimal:** `B1 H(A)G` (16)

![Turn 5 Board (MAGPIE): B1 H(A)G](./boards/turn-05-B1-HAG.svg)

</details>

### Turn 6 (`?CGNRVY` — Middle, Bag: 46)

- **Played:** `12D (E)NVY` (10, lv `?CGR`) — Macondo: 🟠 Medium (4.0%, -7.7 eq) | MAGPIE: 🟠 Medium (4.7%)
- **Optimal:** `10C V(A)C` (8, lv `?GNRY`)
- **Coaching:** Played 12D (E)NVY for 10 points, leaving ?CGR. Both engines flag this as a medium mistake, noting that 10C V(A)C preserves a superior vowel-consonant distribution.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>10C V(A)C</code> (8) | Rack: <code>?CGNRVY</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 10C V(A)C](./boards/turn-06-10C-VAC.svg)

</details>

### Turn 7 (`?CCGORZ` — Middle, Bag: 43)

- **Played:** `10B CZ(A)R` (21, lv `?CGO`) — ✅ Optimal
- **Optimal:** `10B CZ(A)R` (21, lv `?CGO`)
- **Coaching:** Played 10B CZ(A)R for 21 points, leaving ?CGO. Both engines agree this is the optimal use of the heavy consonant cluster.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>10B CZ(A)R</code> (21) | Rack: <code>?CCGORZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 10B CZ(A)R](./boards/turn-07-10B-CZAR.svg)

</details>

### Turn 8 (`?CGIMOQ` — Middle, Bag: 37 | Clock: 9:43)

- **Played:** `B10 (C)OMIC` (22, lv `?GQ`) — Macondo: 🟠 Medium (5.7%, -10.0 eq) | MAGPIE: 🟠 Medium (6.2%, -10.7 eq)
- **Optimal (Macondo):** `4J MOG` (21, lv `?CIQ`)
- **Optimal (MAGPIE):** `4J MOC` (23, lv `?GIQ`)
- **Coaching:** Played B10 (C)OMIC for 22 points, leaving ?GQ. Both engines assess this as a medium mistake, preferring alternate placements like 4J MOG or 4J MOC to manage the Q more efficiently.

<details>
<summary>Boards on Turn 8 — Macondo: <code>4J MOG</code> (21) | MAGPIE: <code>4J MOC</code> (23) | Rack: <code>?CGIMOQ</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `4J MOG` (21)

![Turn 8 Board (Macondo): 4J MOG](./boards/turn-08-4J-MOG.svg)

**MAGPIE Optimal:** `4J MOC` (23)

![Turn 8 Board (MAGPIE): 4J MOC](./boards/turn-08-4J-MOC.svg)

</details>

### Turn 9 (`?EGLOQS` — Middle, Bag: 30 | Clock: 8:34)

- **Played:** `13A Q(I)` (11, lv `?EGLOS`) — Macondo: 🟡 Small (1.7%, -2.8 eq) | MAGPIE: 🟡 Small (1.1%, -5.6 eq)
- **Optimal:** `13A Q(I)S` (24, lv `?EGLO`)
- **Coaching:** Played 13A Q(I) for 11 points, leaving ?EGLOS. Both engines agree this is a small inaccuracy compared to playing 13A Q(I)S for higher immediate return.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>13A Q(I)S</code> (24) | Rack: <code>?EGLOQS</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 13A Q(I)S](./boards/turn-09-13A-QIS.svg)

</details>

### Turn 10 (`?EGGLOS` — Middle, Bag: 24)

- **Played:** `11G bOGGLES` (70) — Macondo: 🟡 Small (3.0%, -0.3 eq) | MAGPIE: ❌ Large (8.5%)
- **Optimal:** `I8 SLOGGEd` (70)
- **Coaching:** Played 11G bOGGLES for 70 points, leaving an empty leave. Macondo flags this as a small loss, whereas MAGPIE evaluates it as a large mistake because I8 SLOGGEd offered a superior alternative.

<details>
<summary>Board on Turn 10 — Optimal (Macondo & MAGPIE): <code>I8 SLOGGEd</code> (70) | Rack: <code>?EGGLOS</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

![Turn 10 Board: I8 SLOGGEd](./boards/turn-10-I8-SLOGGEd.svg)

</details>

### Turn 11 (`ADEOPRU` — Middle, Bag: 11 | Clock: 4:02)

- **Played:** `14I POURED` (26, lv `A`) — Macondo: ❌ Large (33.6%, -50.9 eq) | MAGPIE: ❌ Large (22.7%, -42.9 eq)
- **Optimal:** `K8 POU(L)ARDE` (61)
- **Coaching:** Played 14I POURED for 26 points, leaving A. Both engines mark this as a large mistake, missing the much higher-scoring K8 POU(L)ARDE conversion.

<details>
<summary>Board on Turn 11 — Optimal (Macondo & MAGPIE): <code>K8 POU(L)ARDE</code> (61) | Rack: <code>ADEOPRU</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

![Turn 11 Board: K8 POU(L)ARDE](./boards/turn-11-K8-POULARDE.svg)

</details>

### Turn 12 (`ADGISUW` — Endgame, Bag: 0)

- **Played:** `N4 DAW` (33, lv `GISU`) — Macondo: 🟡 Small (+7 pts) | MAGPIE: 🟡 Suboptimal (+7 pts, -7.0 eq)
- **Optimal:** `15M WAG` (29, lv `DISU`)
- **Coaching:** Played N4 DAW for 33 points, leaving GISU in the endgame. Both engines suggest 15M WAG as a better finishing option.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>15M WAG</code> (29) | Rack: <code>ADGISUW</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 15M WAG](./boards/turn-12-15M-WAG.svg)

</details>

### Turn 13 (`GISU` — Endgame, Bag: 0 | Clock: ⏱️ 1:56)

- **Played:** `A13 (QI)S` (36, lv `GIU`) — ✅ Optimal
- **Optimal:** `A13 (QI)S` (36, lv `GIU`)
- **Coaching:** Played A13 (QI)S for 36 points, leaving GIU to close the game. Both engines confirm this is the optimal endgame play.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>A13 (QI)S</code> (36) | Rack: <code>GISU</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: A13 (QI)S](./boards/turn-13-A13-QIS.svg)

</details>
