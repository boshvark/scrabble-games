# Scrabble Game Analysis: Mike Thelen vs. Kevin Fraley

- **Final Score:** Mike Thelen 548 – Kevin Fraley 339
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 5 | 2.1% | 6/0/2 | 3.20 | 1762 | 3 |
| MAGPIE | MikeThelen | 13 | 7 | 2.3% | 3/1/2 | 3.10 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `BDEHJNT` | `8G NTH` (12, lv `BDEJ`) | 🟡 Small: `8F NTH` (12, 0.3%) | 🟡 Small: `8F NTH` (12, 0.8%) | 24:26 |
| 2 | Early (80) | `BDDEIJT` | `(exch BDJEDIT)` (0) | ❌ Large: `10E DEBT` (24, 10.4%) | ❌ Large: `10E DEBT` (24, 10.6%) | 22:59 |
| 3 | Early (73) | `?AAISTU` | `L4 AmAUTIS` (74) | ✅ Optimal (`L4 yAUTIAS`, 74) | ✅ Optimal | 20:58 |
| 4 | Early (64) | `AFINSTV` | `9K V(I)N` (20, lv `AFIST`) | 🟡 Small: `6K F(A)VA` (12, 1.7%) | 🟡 Small: `9K F(I)N` (20, 1.2%) | 20:07 |
| 5 | Early (59) | `AFFIOST` | `8L (T)IFF` (32, lv `AOST`) | 🟡 Small: `8L (T)OFF` (32, 2.5%) | 🟡 Small: `8L (T)OFF` (32, 2.6%) | 19:16 |
| 6 | Early (56) | `AELOSTW` | `9J O(VIN)E` (16, lv `ALSTW`) | ❌ Large: `N8 (F)OWL` (25, 7.4%) | ❌ Large: `N8 (F)OWL` (25, 9.9%) | 17:46 |
| 7 | Middle (49) | `AELSTTW` | `15H WATTLES` (95) | ✅ Optimal | ✅ Optimal | 16:13 |
| 8 | Middle (40) | `BEGIJNQ` | `E10 (C)INQ` (30, lv `BEGJ`) | 🟡 Small: `13K NIQ(A)B` (32, 2.3%) | 🟠 Medium: `13K NIQ(A)B` (32, 4.3%) | 15:10 |
| 9 | Middle (35) | `ABEGGJR` | `5D JAGGER` (39, lv `B`) | ✅ Optimal | ✅ Optimal | 14:45 |
| 10 | Middle (25) | `ABEILRV` | `E1 VARI(A)BLE` (63, lv `O`) | ✅ Optimal | ✅ Optimal (`L12 MOO(L)`, 26) | 14:04 |
| 11 | Middle (14) | `EIMOOPR` | `B2 MEROPI(A)` (34, lv `O`) | 🟡 Small: `C8 (Z)OOMER` (36, 0.1%) | ✅ Optimal | 9:40 |
| 12 | EarlyPE (4) | `?BDEEOO` | `A8 (R)EBOOtED` (83) | 🟡 Small: `6E (B)O` (11, +7 pts) | ✅ Optimal | 7:32 |
| 13 | Endgame (0) | `ALMP` | `K4 PALM` (34) | ✅ Optimal | - | - |

---

## High-Level Summary

Mike Thelen defeated Kevin Fraley 548-339 in a lopsided contest, despite logging multiple engine-flagged medium and large mistakes across both Macondo and MAGPIE. The winner maintained strong board control and capitalized on high-scoring opportunities like 15H WATTLES, offsetting early tactical inaccuracies and heavy tile dumps. Both engines recorded an average win-loss around 2.1-2.3% with a mistake index hovering near 3.10-3.20, indicating a game decided more by raw scoring output and bingo execution than surgical precision.

## Key Mistake Patterns & Top Takeaways

1. Manage heavy, unplayable clusters with targeted exchanges rather than stalling the rack with low-scoring defensive drops; Turn 2 demonstrated that holding dead power tiles through a bad rack leave severely damages board equity.
2. Prioritize active scoring lanes and leave synergy over minor defensive interlocks, as seen on Turn 6 where failing to seize the open board geometry cost significant equity compared to optimal development.
3. Track tile distributions rigorously in the pre-endgame phase to maximize high-scoring closures and prevent opponents from finding open triple-word counters.

## Clock & Time-Trouble Review

Time management was generally well-handled, with ample clock remaining throughout the early and middle game stages (staying above seven minutes even heading into the endgame). No significant mistakes were attributable to acute time pressure, as the player maintained a steady pace without dipping into time trouble.

## Turn-by-Turn Coaching Notes

### Turn 1 (`BDEHJNT` — Early, Bag: 86 | Clock: 24:26)

- **Played:** `8G NTH` (12, lv `BDEJ`) — Macondo: 🟡 Small (0.3%, -0.8 eq) | MAGPIE: 🟡 Small (0.8%, -2.0 eq)
- **Optimal:** `8F NTH` (12, lv `BDEJ`)
- **Coaching:** Both engines agree that 8G NTH is a sound opening play, with Macondo and MAGPIE identifying 8F NTH as a microscopic fractional improvement leaving identical BDEJ.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>8F NTH</code> (12) | Rack: <code>BDEHJNT</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: 8F NTH](./boards/turn-01-8F-NTH.svg)

</details>

### Turn 2 (`BDDEIJT` — Early, Bag: 80 | Clock: 22:59)

- **Played:** `(exch BDJEDIT)` (0) — Macondo: ❌ Large (10.4%) | MAGPIE: ❌ Large (10.6%)
- **Optimal:** `10E DEBT` (24, lv `DIJ`)
- **Coaching:** Both engines flag (exch BDJEDIT) as a large error (-10.4% / -10.6% loss), highlighting that dumping or exchanging out of a clumsy early rack cost massive board equity compared to developing 10E DEBT.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>10E DEBT</code> (24) | Rack: <code>BDDEIJT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: 10E DEBT](./boards/turn-02-10E-DEBT.svg)

</details>

### Turn 3 (`?AAISTU` — Early, Bag: 73 | Clock: 20:58)

- **Played:** `L4 AmAUTIS` (74) — ✅ Optimal
- **Optimal (Macondo):** `L4 yAUTIAS` (74)
- **Optimal (MAGPIE):** `L4 AmAUTIS` (74)
- **Coaching:** Both engines rate L4 AmAUTIS as an optimal play yielding 74 points, though Macondo slightly prefers the blank placement spelling yAUTIAS.

<details>
<summary>Boards on Turn 3 — Macondo: <code>L4 yAUTIAS</code> (74) | MAGPIE: <code>L4 AmAUTIS</code> (74) | Rack: <code>?AAISTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `L4 yAUTIAS` (74)

![Turn 3 Board (Macondo): L4 yAUTIAS](./boards/turn-03-L4-yAUTIAS.svg)

**MAGPIE Optimal:** `L4 AmAUTIS` (74)

![Turn 3 Board (MAGPIE): L4 AmAUTIS](./boards/turn-03-L4-AmAUTIS.svg)

</details>

### Turn 4 (`AFINSTV` — Early, Bag: 64 | Clock: 20:07)

- **Played:** `9K V(I)N` (20, lv `AFIST`) — Macondo: 🟡 Small (1.7%, -3.5 eq) | MAGPIE: 🟡 Small (1.2%, -2.6 eq)
- **Optimal (Macondo):** `6K F(A)VA` (12, lv `INST`)
- **Optimal (MAGPIE):** `9K F(I)N` (20, lv `AISTV`)
- **Coaching:** Both engines classify 9K V(I)N as a minor inaccuracy, with Macondo preferring 6K F(A)VA and MAGPIE favoring 9K F(I)N for a slightly cleaner continuation.

<details>
<summary>Boards on Turn 4 — Macondo: <code>6K F(A)VA</code> (12) | MAGPIE: <code>9K F(I)N</code> (20) | Rack: <code>AFINSTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `6K F(A)VA` (12)

![Turn 4 Board (Macondo): 6K F(A)VA](./boards/turn-04-6K-FAVA.svg)

**MAGPIE Optimal:** `9K F(I)N` (20)

![Turn 4 Board (MAGPIE): 9K F(I)N](./boards/turn-04-9K-FIN.svg)

</details>

### Turn 5 (`AFFIOST` — Early, Bag: 59 | Clock: 19:16)

- **Played:** `8L (T)IFF` (32, lv `AOST`) — Macondo: 🟡 Small (2.5%, -4.7 eq) | MAGPIE: 🟡 Small (2.6%, -5.9 eq)
- **Optimal:** `8L (T)OFF` (32, lv `AIST`)
- **Coaching:** Both engines agree that 8L (T)IFF is a solid small mistake compared to the optimal 8L (T)OFF, maintaining a reasonable AOST leave.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>8L (T)OFF</code> (32) | Rack: <code>AFFIOST</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 8L (T)OFF](./boards/turn-05-8L-TOFF.svg)

</details>

### Turn 6 (`AELOSTW` — Early, Bag: 56 | Clock: 17:46)

- **Played:** `9J O(VIN)E` (16, lv `ALSTW`) — Macondo: ❌ Large (7.4%, -14.5 eq) | MAGPIE: ❌ Large (9.9%)
- **Optimal:** `N8 (F)OWL` (25, lv `AEST`)
- **Coaching:** Both engines heavily penalize 9J O(VIN)E as a large error (-7.4% to -9.9% loss), missing the superior N8 (F)OWL developing better board structure and leave (AEST).

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>N8 (F)OWL</code> (25) | Rack: <code>AELOSTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: N8 (F)OWL](./boards/turn-06-N8-FOWL.svg)

</details>

### Turn 7 (`AELSTTW` — Middle, Bag: 49 | Clock: 16:13)

- **Played:** `15H WATTLES` (95) — ✅ Optimal
- **Optimal:** `15H WATTLES` (95)
- **Coaching:** Both engines rate 15H WATTLES as an optimal, unchallenged 95-point bingo that fully capitalizes on the board layout.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>15H WATTLES</code> (95) | Rack: <code>AELSTTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: 15H WATTLES](./boards/turn-07-15H-WATTLES.svg)

</details>

### Turn 8 (`BEGIJNQ` — Middle, Bag: 40 | Clock: 15:10)

- **Played:** `E10 (C)INQ` (30, lv `BEGJ`) — Macondo: 🟡 Small (2.3%, -9.4 eq) | MAGPIE: 🟠 Medium (4.3%, -10.9 eq)
- **Optimal:** `13K NIQ(A)B` (32, lv `EGJ`)
- **Coaching:** Macondo rates E10 (C)INQ as a small error while MAGPIE flags it as a medium mistake (-4.3%), both preferring 13K NIQ(A)B to leverage better power-tile positioning.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>13K NIQ(A)B</code> (32) | Rack: <code>BEGIJNQ</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 13K NIQ(A)B](./boards/turn-08-13K-NIQAB.svg)

</details>

### Turn 9 (`ABEGGJR` — Middle, Bag: 35 | Clock: 14:45)

- **Played:** `5D JAGGER` (39, lv `B`) — ✅ Optimal
- **Optimal:** `5D JAGGER` (39, lv `B`)
- **Coaching:** Both engines agree that 5D JAGGER is optimal, cleanly dumping the heavy duplicates while retaining a single trailing B.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>5D JAGGER</code> (39) | Rack: <code>ABEGGJR</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 5D JAGGER](./boards/turn-09-5D-JAGGER.svg)

</details>

### Turn 10 (`ABEILRV` — Middle, Bag: 25 | Clock: 14:04)

- **Played:** `E1 VARI(A)BLE` (63, lv `O`) — ✅ Optimal
- **Optimal (Macondo):** `E1 VARI(A)BLE` (63)
- **Optimal (MAGPIE):** `L12 MOO(L)` (26, lv `EIPR`)
- **Coaching:** Macondo finds E1 VARI(A)BLE optimal for 63 points, whereas MAGPIE diverges completely in its internal evaluation rollout, suggesting alternative lower-scoring lines.

<details>
<summary>Boards on Turn 10 — Macondo: <code>E1 VARI(A)BLE</code> (63) | MAGPIE: <code>L12 MOO(L)</code> (26) | Rack: <code>ABEILRV</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `E1 VARI(A)BLE` (63)

![Turn 10 Board (Macondo): E1 VARI(A)BLE](./boards/turn-10-E1-VARIABLE.svg)

**MAGPIE Optimal:** `L12 MOO(L)` (26)

![Turn 10 Board (MAGPIE): L12 MOO(L)](./boards/turn-10-L12-MOOL.svg)

</details>

### Turn 11 (`EIMOOPR` — Middle, Bag: 14 | Clock: 9:40)

- **Played:** `B2 MEROPI(A)` (34, lv `O`) — Macondo: 🟡 Small (0.1%, -4.5 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `C8 (Z)OOMER` (36, lv `IP`)
- **Optimal (MAGPIE):** `A8 (R)EBOOtED` (83)
- **Coaching:** Macondo prefers C8 (Z)OOMER as a small error compared to the played B2 MEROPI(A), while MAGPIE evaluates a completely different set of candidate plays in this phase.

<details>
<summary>Boards on Turn 11 — Macondo: <code>C8 (Z)OOMER</code> (36) | MAGPIE: <code>A8 (R)EBOOtED</code> (83) | Rack: <code>EIMOOPR</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `C8 (Z)OOMER` (36)

![Turn 11 Board (Macondo): C8 (Z)OOMER](./boards/turn-11-C8-ZOOMER.svg)

**MAGPIE Optimal:** `A8 (R)EBOOtED` (83)

![Turn 11 Board (MAGPIE): A8 (R)EBOOtED](./boards/turn-11-A8-REBOOtED.svg)

</details>

### Turn 12 (`?BDEEOO` — EarlyPE, Bag: 4 | Clock: 7:32)

- **Played:** `A8 (R)EBOOtED` (83) — Macondo: 🟡 Small (+7 pts, -6.7 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `6E (B)O` (11, lv `?BDEEO`)
- **Optimal (MAGPIE):** `K4 PALM` (34)
- **Coaching:** Macondo evaluates A8 (R)EBOOtED as a small tactical inaccuracy, whereas MAGPIE registers K4 PALM as its top choice in the pre-endgame transition.

<details>
<summary>Boards on Turn 12 — Macondo: <code>6E (B)O</code> (11) | MAGPIE: <code>K4 PALM</code> (34) | Rack: <code>?BDEEOO</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `6E (B)O` (11)

![Turn 12 Board (Macondo): 6E (B)O](./boards/turn-12-6E-BO.svg)

**MAGPIE Optimal:** `K4 PALM` (34)

![Turn 12 Board (MAGPIE): K4 PALM](./boards/turn-12-K4-PALM.svg)

</details>

### Turn 13 (`ALMP` — Endgame, Bag: 0)

- **Played:** `K4 PALM` (34) — ✅ Optimal
- **Optimal:** `K4 PALM` (34)
- **Coaching:** Macondo confirms K4 PALM as the optimal endgame outplay to close the board cleanly for 34 points.

<details>
<summary>Board on Turn 13 — Optimal (Macondo): <code>K4 PALM</code> (34) | Rack: <code>ALMP</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: K4 PALM](./boards/turn-13-K4-PALM.svg)

</details>
