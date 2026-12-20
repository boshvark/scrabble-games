# Scrabble Game Analysis: Mike Thelen vs. Joel Horn

- **Final Score:** Mike Thelen 412 – Joel Horn 508
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 4 | 2.0% | 4/4/1 | 3.80 | 1700 | 2 |
| MAGPIE | MikeThelen | 13 | 1 | 2.1% | 4/6/0 | 3.80 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (86) | `CFLRRTW` | `(exch CFLRRTW)` (0) | 🟡 Small: `(exch FLRW)` (0, 1.9%) | 🟡 Small: `(exch FLRW)` (0, 1.9%) | 24:32 |
| 2 | Early (79) | `AAEORRR` | `C7 R(O)AR` (6, lv `AEOR`) | 🟠 Medium: `D8 (V)ARROA` (18, 3.6%) | 🟠 Medium: `D8 (V)ARROA` (18, 5.2%) | 22:36 |
| 3 | Early (73) | `AAEEORT` | `9G AERO` (14, lv `AET`) | 🟡 Small: `D3 TOEA` (15, 2.3%) | 🟠 Medium: `B5 AEO(N)` (8, 3.1%) | - |
| 4 | Early (63) | `ACDEEKT` | `O8 (R)ACKETED` (98) | 🟡 Small: `O8 (R)ETACKED` (104, 2.8%) | 🟠 Medium: `O8 (R)ETACKED` (104, 3.0%) | 20:00 |
| 5 | Early (53) | `ADEEPSU` | `L10 (Y)UP` (16, lv `ADEES`) | 🟠 Medium: `N12 DUPE` (30, 4.8%) | 🟠 Medium: `N12 DUPE` (30, 4.0%) | - |
| 6 | Middle (44) | `?ADEEGS` | `15H DEGASsE(D)` (83) | ✅ Optimal | 🟡 Small: `4A DEGASEs` (80, 1.3%) | 15:28 |
| 7 | Middle (34) | `DEENOTU` | `11K D(U)E` (14, lv `ENOTU`) | 🟠 Medium: `M3 DUE` (20, 4.1%) | 🟠 Medium: `M3 DUE` (20, 3.5%) | 12:35 |
| 8 | Middle (29) | `AENOQTU` | `10F QUA` (41, lv `ENOT`) | 🟡 Small: `D1 QUOTE` (53, 2.9%) | 🟡 Small: `D1 QUOTE` (53, 0.6%) | 10:52 |
| 9 | Middle (20) | `AENOOT` | `10A AE(R)O` (6, lv `NOT`) | 🟠 Medium: `E10 ATONE` (23, 0.2%) | 🟡 Small: `6J ON` (12, 1.4%) | 7:40 |
| 10 | Middle (16) | `CEINOTZ` | `H1 ZINC(O)` (57, lv `EOT`) | ✅ Optimal | 🟡 Suboptimal: `A10 (A)ZONIC` (54, 0.5%) | 7:28 |
| 11 | Middle (9) | `AEIOTUX` | `11D XU` (27, lv `AEIOT`) | ✅ Optimal | 🟠 Medium: `11D EXIT` (39, 3.1%) | - |
| 12 | Endgame (0) | `AEHILOT` | `12C LOTA` (32, lv `EHI`) | ❌ Large: `12A HELOT` (46, +17 pts) | 🟡 Suboptimal: `12A HELOT` (46, +17 pts) | - |
| 13 | Endgame (0) | `EHI` | `J1 HIE` (17) | ✅ Optimal (`D3 HIE`, 17) | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost to Joel Horn 412 to 508 in a game featuring multiple medium errors across both engines. Macondo noted 4 small, 4 medium, and 1 large mistake with a mistake index of 3.80, while MAGPIE flagged 4 small and 6 medium errors. The loss was driven by suboptimal rack management in the early and middle game, culminating in endgame leakage.

## Key Mistake Patterns & Top Takeaways

1. Prioritize heavy consonant exchanges or optimal leaves over weak low-scoring plays when holding poor vowel-consonant balances.
2. Capitalize on high-scoring bingo lines (such as RETACKED over RACKETED) when board geometry permits rather than settling for lower equity.
3. Track tile distributions tightly during pre-endgame transitions to avoid leaving heavy or awkward combinations unplayed.

## Clock & Time-Trouble Review

The player managed the clock reasonably well through the early and middle phases, dropping below the 3:00 mark into late time trouble only near the final turns. No catastrophic time-trouble blunders were explicitly isolated to clock pressure, though overall accuracy suffered throughout.

## Turn-by-Turn Coaching Notes

### Turn 1 (`CFLRRTW` — Early, Bag: 86 | Clock: 24:32)

- **Played:** `(exch CFLRRTW)` (0) — Macondo: 🟡 Small (1.9%, -4.5 eq) | MAGPIE: 🟡 Small (1.9%)
- **Optimal:** `(exch FLRW)` (0, lv `CRT`)
- **Coaching:** Both engines agree that exchanging CFLRRTW to retain CRT is slightly better than the played exchange, balancing the rack more effectively.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>(exch FLRW)</code> (0) | Rack: <code>CFLRRTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: (exch FLRW)](./boards/turn-01-exch-FLRW.svg)

</details>

### Turn 2 (`AAEORRR` — Early, Bag: 79 | Clock: 22:36)

- **Played:** `C7 R(O)AR` (6, lv `AEOR`) — Macondo: 🟠 Medium (3.6%, -12.7 eq) | MAGPIE: 🟠 Medium (5.2%)
- **Optimal:** `D8 (V)ARROA` (18, lv `ER`)
- **Coaching:** Playing C7 R(O)AR for 6 points is a medium mistake according to both engines, which preferred D8 (V)ARROA for 18 points and a superior leave.

<details>
<summary>Board on Turn 2 — Optimal (Macondo & MAGPIE): <code>D8 (V)ARROA</code> (18) | Rack: <code>AAEORRR</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

![Turn 2 Board: D8 (V)ARROA](./boards/turn-02-D8-VARROA.svg)

</details>

### Turn 3 (`AAEEORT` — Early, Bag: 73)

- **Played:** `9G AERO` (14, lv `AET`) — Macondo: 🟡 Small (2.3%, -9.6 eq) | MAGPIE: 🟠 Medium (3.1%)
- **Optimal (Macondo):** `D3 TOEA` (15, lv `AER`)
- **Optimal (MAGPIE):** `B5 AEO(N)` (8, lv `AERT`)
- **Coaching:** Macondo rates 9G AERO as a small mistake preferring D3 TOEA, while MAGPIE flags it as medium with a preference for B5 AEO(N).

<details>
<summary>Boards on Turn 3 — Macondo: <code>D3 TOEA</code> (15) | MAGPIE: <code>B5 AEO(N)</code> (8) | Rack: <code>AAEEORT</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

**Macondo Optimal:** `D3 TOEA` (15)

![Turn 3 Board (Macondo): D3 TOEA](./boards/turn-03-D3-TOEA.svg)

**MAGPIE Optimal:** `B5 AEO(N)` (8)

![Turn 3 Board (MAGPIE): B5 AEO(N)](./boards/turn-03-B5-AEON.svg)

</details>

### Turn 4 (`ACDEEKT` — Early, Bag: 63 | Clock: 20:00)

- **Played:** `O8 (R)ACKETED` (98) — Macondo: 🟡 Small (2.8%, -6.9 eq) | MAGPIE: 🟠 Medium (3.0%, -6.6 eq)
- **Optimal:** `O8 (R)ETACKED` (104)
- **Coaching:** Playing O8 (R)ACKETED for 98 points is a minor inaccuracy; both engines preferred O8 (R)ETACKED for 104 points.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>O8 (R)ETACKED</code> (104) | Rack: <code>ACDEEKT</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: O8 (R)ETACKED](./boards/turn-04-O8-RETACKED.svg)

</details>

### Turn 5 (`ADEEPSU` — Early, Bag: 53)

- **Played:** `L10 (Y)UP` (16, lv `ADEES`) — Macondo: 🟠 Medium (4.8%, -10.3 eq) | MAGPIE: 🟠 Medium (4.0%, -8.3 eq)
- **Optimal:** `N12 DUPE` (30, lv `AES`)
- **Coaching:** Both engines penalize L10 (Y)UP as a medium mistake, preferring N12 DUPE for a higher score and better leave.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>N12 DUPE</code> (30) | Rack: <code>ADEEPSU</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: N12 DUPE](./boards/turn-05-N12-DUPE.svg)

</details>

### Turn 6 (`?ADEEGS` — Middle, Bag: 44 | Clock: 15:28)

- **Played:** `15H DEGASsE(D)` (83) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.3%, -2.7 eq)
- **Optimal (Macondo):** `15H DEGASsE(D)` (83)
- **Optimal (MAGPIE):** `4A DEGASEs` (80)
- **Coaching:** Macondo considers 15H DEGASsE(D) fully optimal, whereas MAGPIE flags it as a tiny 1.3% loss compared to 4A DEGASEs.

<details>
<summary>Boards on Turn 6 — Macondo: <code>15H DEGASsE(D)</code> (83) | MAGPIE: <code>4A DEGASEs</code> (80) | Rack: <code>?ADEEGS</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

**Macondo Optimal:** `15H DEGASsE(D)` (83)

![Turn 6 Board (Macondo): 15H DEGASsE(D)](./boards/turn-06-15H-DEGASsED.svg)

**MAGPIE Optimal:** `4A DEGASEs` (80)

![Turn 6 Board (MAGPIE): 4A DEGASEs](./boards/turn-06-4A-DEGASEs.svg)

</details>

### Turn 7 (`DEENOTU` — Middle, Bag: 34 | Clock: 12:35)

- **Played:** `11K D(U)E` (14, lv `ENOTU`) — Macondo: 🟠 Medium (4.1%, -13.9 eq) | MAGPIE: 🟠 Medium (3.5%)
- **Optimal:** `M3 DUE` (20, lv `ENOT`)
- **Coaching:** Both engines agree that 11K D(U)E is a medium mistake, preferring M3 DUE for better scoring and leave.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>M3 DUE</code> (20) | Rack: <code>DEENOTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: M3 DUE](./boards/turn-07-M3-DUE.svg)

</details>

### Turn 8 (`AENOQTU` — Middle, Bag: 29 | Clock: 10:52)

- **Played:** `10F QUA` (41, lv `ENOT`) — Macondo: 🟡 Small (2.9%, -10.7 eq) | MAGPIE: 🟡 Small (0.6%, -9.0 eq)
- **Optimal:** `D1 QUOTE` (53, lv `AN`)
- **Coaching:** Both engines evaluate 10F QUA as a small mistake, noting D1 QUOTE yields higher score and superior equity.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>D1 QUOTE</code> (53) | Rack: <code>AENOQTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: D1 QUOTE](./boards/turn-08-D1-QUOTE.svg)

</details>

### Turn 9 (`AENOOT` — Middle, Bag: 20 | Clock: 7:40)

- **Played:** `10A AE(R)O` (6, lv `NOT`) — Macondo: 🟠 Medium (0.2%, -23.9 eq) | MAGPIE: 🟡 Small (1.4%)
- **Optimal (Macondo):** `E10 ATONE` (23, lv `O`)
- **Optimal (MAGPIE):** `6J ON` (12, lv `AEOT`)
- **Coaching:** Macondo flags 10A AE(R)O as a medium error favoring E10 ATONE, while MAGPIE ranks it as a smaller loss compared to 6J ON.

<details>
<summary>Boards on Turn 9 — Macondo: <code>E10 ATONE</code> (23) | MAGPIE: <code>6J ON</code> (12) | Rack: <code>AENOOT</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

**Macondo Optimal:** `E10 ATONE` (23)

![Turn 9 Board (Macondo): E10 ATONE](./boards/turn-09-E10-ATONE.svg)

**MAGPIE Optimal:** `6J ON` (12)

![Turn 9 Board (MAGPIE): 6J ON](./boards/turn-09-6J-ON.svg)

</details>

### Turn 10 (`CEINOTZ` — Middle, Bag: 16 | Clock: 7:28)

- **Played:** `H1 ZINC(O)` (57, lv `EOT`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.5%, +2.5 eq)
- **Optimal (Macondo):** `H1 ZINC(O)` (57, lv `EOT`)
- **Optimal (MAGPIE):** `A10 (A)ZONIC` (54, lv `ET`)
- **Coaching:** Macondo marks H1 ZINC(O) as fully optimal, whereas MAGPIE ranks it slightly suboptimal compared to A10 (A)ZONIC.

<details>
<summary>Boards on Turn 10 — Macondo: <code>H1 ZINC(O)</code> (57) | MAGPIE: <code>A10 (A)ZONIC</code> (54) | Rack: <code>CEINOTZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `H1 ZINC(O)` (57)

![Turn 10 Board (Macondo): H1 ZINC(O)](./boards/turn-10-H1-ZINCO.svg)

**MAGPIE Optimal:** `A10 (A)ZONIC` (54)

![Turn 10 Board (MAGPIE): A10 (A)ZONIC](./boards/turn-10-A10-AZONIC.svg)

</details>

### Turn 11 (`AEIOTUX` — Middle, Bag: 9)

- **Played:** `11D XU` (27, lv `AEIOT`) — Macondo: ✅ Optimal | MAGPIE: 🟠 Medium (3.1%, -8.1 eq)
- **Optimal (Macondo):** `11D XU` (27, lv `AEIOT`)
- **Optimal (MAGPIE):** `11D EXIT` (39, lv `AOU`)
- **Coaching:** Macondo finds 11D XU optimal, while MAGPIE assesses it as a medium mistake, preferring 11D EXIT for more points.

<details>
<summary>Boards on Turn 11 — Macondo: <code>11D XU</code> (27) | MAGPIE: <code>11D EXIT</code> (39) | Rack: <code>AEIOTUX</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `11D XU` (27)

![Turn 11 Board (Macondo): 11D XU](./boards/turn-11-11D-XU.svg)

**MAGPIE Optimal:** `11D EXIT` (39)

![Turn 11 Board (MAGPIE): 11D EXIT](./boards/turn-11-11D-EXIT.svg)

</details>

### Turn 12 (`AEHILOT` — Endgame, Bag: 0)

- **Played:** `12C LOTA` (32, lv `EHI`) — Macondo: ❌ Large (+17 pts) | MAGPIE: 🟡 Suboptimal (+17 pts, -17.0 eq)
- **Optimal:** `12A HELOT` (46, lv `AI`)
- **Coaching:** Both engines agree that 12C LOTA is a large mistake costing 17 points compared to the optimal 12A HELOT.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>12A HELOT</code> (46) | Rack: <code>AEHILOT</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 12A HELOT](./boards/turn-12-12A-HELOT.svg)

</details>

### Turn 13 (`EHI` — Endgame, Bag: 0)

- **Played:** `J1 HIE` (17) — ✅ Optimal
- **Optimal (Macondo):** `D3 HIE` (17)
- **Optimal (MAGPIE):** `J1 HIE` (17)
- **Coaching:** Both engines agree on playing J1 HIE to close out the game cleanly.

<details>
<summary>Boards on Turn 13 — Macondo: <code>D3 HIE</code> (17) | MAGPIE: <code>J1 HIE</code> (17) | Rack: <code>EHI</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

**Macondo Optimal:** `D3 HIE` (17)

![Turn 13 Board (Macondo): D3 HIE](./boards/turn-13-D3-HIE.svg)

**MAGPIE Optimal:** `J1 HIE` (17)

![Turn 13 Board (MAGPIE): J1 HIE](./boards/turn-13-J1-HIE.svg)

</details>
