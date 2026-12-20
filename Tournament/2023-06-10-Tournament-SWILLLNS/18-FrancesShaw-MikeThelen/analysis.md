# Scrabble Game Analysis: Frances Shaw vs. Mike Thelen

- **Final Score:** Frances Shaw 328 – Mike Thelen 482
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 15 | 5 | 1.9% | 6/2/2 | 4.20 | 1650 | 3 |
| MAGPIE | MikeThelen | 15 | 6 | 3.3% | 4/4/1 | 3.80 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (83) | `?BCEIOR` | `9I aEROBIC` (66) | ❌ Large: `J2 CORBIEs` (80, 9.2%) | 🟠 Medium: `J2 CORBIEs` (80, 6.5%) | - |
| 2 | Early (74) | `AGISTTU` | `G8 (J)UG` (12, lv `AISTT`) | 🟡 Small: `L7 AG(O)UTI` (18, 1.9%) | 🟠 Medium: `10E GUTTA` (12, 5.6%) | 18:50 |
| 3 | Early (70) | `AEISTTW` | `K7 WA(R)TIEST` (72) | ✅ Optimal | ✅ Optimal | - |
| 4 | Early (56) | `AADEFIN` | `12D FAD` (31, lv `AEIN`) | 🟡 Small: `12A FAENA` (34, 1.0%) | ✅ Optimal | 14:49 |
| 5 | Early (51) | `AAEINST` | `6E TAENIAS` (73) | 🟠 Medium: `13G ENTA(S)IAS` (85, 6.7%) | ❌ Large: `13G ENTA(S)IAS` (85, 21.2%) | 13:20 |
| 6 | Middle (42) | `DIQTVYZ` | `5D TIZ` (39, lv `DQVY`) | ✅ Optimal | ✅ Optimal | 11:09 |
| 7 | Middle (36) | `DEHNQVY` | `I5 Q(I)` (11, lv `DEHNVY`) | 🟡 Small: `N12 VEND` (20, 2.8%) | 🟠 Medium: `N12 VEND` (20, 5.8%) | - |
| 8 | Middle (32) | `ADEHNVY` | `2A YEH` (35, lv `ADNV`) | 🟠 Medium: `13E NAVY` (23, 3.2%) | 🟠 Medium: `H11 (E)VADE` (39, 4.1%) | 7:58 |
| 9 | Middle (28) | `ADLNORV` | `1A (O)RAD` (22, lv `LNOV`) | 🟡 Small: `1A (O)RAL` (20, 0.4%) | 🟡 Small: `1A (O)RAL` (20, 1.3%) | 6:01 |
| 10 | Middle (23) | `?GLNOTV` | `N6 GO` (11, lv `?LNTV`) | 🟡 Small: `N6 GON(IF)` (19, 0.7%) | 🟡 Small: `13A VOLT` (20, 1.6%) | 5:02 |
| 11 | Middle (18) | `?HLNTUV` | `13C NTH` (26, lv `?LUV`) | ✅ Optimal | 🟡 Small: `L3 LUV` (19, 1.3%) | 4:43 |
| 12 | Middle (11) | `?LNUUVV` | `(exch LVVUU)` (0) | 🟡 Small: `3G ULVa` (12, 0.4%) | 🟡 Small: `(exch LUUV)` (0, 1.4%) | 3:45 |
| 13 | Middle (10) | `?AEILNO` | `10C ALON(G)` (32, lv `?EI`) | ✅ Optimal | ✅ Optimal | ⏱️ 2:06 |
| 14 | EarlyPE (2) | `?AEISVV` | `1I SAVVIE(R)` (17, lv `?`) | ❌ Large: `C9 V(AR)` (10, +53 pts) | ✅ Optimal (`C9 V(AR)`, 10) | - |
| 15 | Endgame (0) | `?GT` | `7D TeG` (22) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost to Frances Shaw 328 to 482, marked by high engine error counts and multiple medium to large mistakes across both engines. Both engines flagged an average win probability loss above 1.9% with a mistake index hovering near 4.0, demonstrating consistent strategic drift. The game's trajectory was heavily damaged by an unchallenged phony bingo on turn 5 and a subsequent inability to efficiently manage power tiles and pre-endgame tile tracking.

## Key Mistake Patterns & Top Takeaways

1. Verify the validity of high-scoring extensions and bingos before committing to the board; playing 6E TAENIAS* as an unchallenged phony that scored zero after engine evaluation severely damaged winning chances.
2. Prioritize flexible leave retention over dumping heavy consonants or redundant vowels, avoiding awkward terminal leaves like ?LNUUVV that force desperate exchanges.
3. Monitor clock pressure carefully during the pre-endgame phase to prevent compounding valuation errors when tile tracking is critical.

## Clock & Time-Trouble Review

The player entered time trouble on turn 13 with 2:06 remaining, reflecting late-game pressure. Earlier turns maintained adequate time buffers above three minutes, meaning earlier errors were tactical or strategic misjudgments rather than time-crunch induced panics.

## Turn-by-Turn Coaching Notes

### Turn 1 (`?BCEIOR` — Early, Bag: 83)

- **Played:** `9I aEROBIC` (66) — Macondo: ❌ Large (9.2%, -22.6 eq) | MAGPIE: 🟠 Medium (6.5%, -13.5 eq)
- **Optimal:** `J2 CORBIEs` (80)
- **Coaching:** Both engines agree that J2 CORBIEs was superior, penalizing 9I aEROBIC as a large to medium mistake for inferior rack leave or scoring equity.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>J2 CORBIEs</code> (80) | Rack: <code>?BCEIOR</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

![Turn 1 Board: J2 CORBIEs](./boards/turn-01-J2-CORBIEs.svg)

</details>

### Turn 2 (`AGISTTU` — Early, Bag: 74 | Clock: 18:50)

- **Played:** `G8 (J)UG` (12, lv `AISTT`) — Macondo: 🟡 Small (1.9%, -3.8 eq) | MAGPIE: 🟠 Medium (5.6%)
- **Optimal (Macondo):** `L7 AG(O)UTI` (18, lv `ST`)
- **Optimal (MAGPIE):** `10E GUTTA` (12, lv `IS`)
- **Coaching:** Macondo prefers L7 AG(O)UTI, while MAGPIE leans toward 10E GUTTA; G8 (J)UG was a medium error in MAGPIE's evaluation due to board control.

<details>
<summary>Boards on Turn 2 — Macondo: <code>L7 AG(O)UTI</code> (18) | MAGPIE: <code>10E GUTTA</code> (12) | Rack: <code>AGISTTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `L7 AG(O)UTI` (18)

![Turn 2 Board (Macondo): L7 AG(O)UTI](./boards/turn-02-L7-AGOUTI.svg)

**MAGPIE Optimal:** `10E GUTTA` (12)

![Turn 2 Board (MAGPIE): 10E GUTTA](./boards/turn-02-10E-GUTTA.svg)

</details>

### Turn 3 (`AEISTTW` — Early, Bag: 70)

- **Played:** `K7 WA(R)TIEST` (72) — ✅ Optimal
- **Optimal:** `K7 WA(R)TIEST` (72)
- **Coaching:** Both engines validate K7 WA(R)TIEST as the optimal play, extracting maximum value from the rack without redundancy.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>K7 WA(R)TIEST</code> (72) | Rack: <code>AEISTTW</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: K7 WA(R)TIEST](./boards/turn-03-K7-WARTIEST.svg)

</details>

### Turn 4 (`AADEFIN` — Early, Bag: 56 | Clock: 14:49)

- **Played:** `12D FAD` (31, lv `AEIN`) — Macondo: 🟡 Small (1.0%, -1.8 eq) | MAGPIE: ✅ Optimal
- **Optimal (Macondo):** `12A FAENA` (34, lv `DI`)
- **Optimal (MAGPIE):** `12D FAD` (31, lv `AEIN`)
- **Coaching:** Macondo slightly prefers 12A FAENA over 12D FAD, though MAGPIE rates the played move as optimal for maintaining the AEIN leave.

<details>
<summary>Boards on Turn 4 — Macondo: <code>12A FAENA</code> (34) | MAGPIE: <code>12D FAD</code> (31) | Rack: <code>AADEFIN</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

**Macondo Optimal:** `12A FAENA` (34)

![Turn 4 Board (Macondo): 12A FAENA](./boards/turn-04-12A-FAENA.svg)

**MAGPIE Optimal:** `12D FAD` (31)

![Turn 4 Board (MAGPIE): 12D FAD](./boards/turn-04-12D-FAD.svg)

</details>

### Turn 5 (`AAEINST` — Early, Bag: 51 | Clock: 13:20)

- **Played:** `6E TAENIAS` (73) — Macondo: 🟠 Medium (6.7%, -21.6 eq) | MAGPIE: ❌ Large (21.2%)
- **Optimal:** `13G ENTA(S)IAS` (85)
- **Coaching:** 6E TAENIAS* was played as an unchallenged phony, scoring 0 according to MAGPIE while missing the optimal 13G ENTA(S)IAS bingo.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>13G ENTA(S)IAS</code> (85) | Rack: <code>AAEINST</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: 13G ENTA(S)IAS](./boards/turn-05-13G-ENTASIAS.svg)

</details>

### Turn 6 (`DIQTVYZ` — Middle, Bag: 42 | Clock: 11:09)

- **Played:** `5D TIZ` (39, lv `DQVY`) — ✅ Optimal
- **Optimal:** `5D TIZ` (39, lv `DQVY`)
- **Coaching:** Both engines confirm 5D TIZ is optimal for dealing with the heavy DQVY combination.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>5D TIZ</code> (39) | Rack: <code>DIQTVYZ</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: 5D TIZ](./boards/turn-06-5D-TIZ.svg)

</details>

### Turn 7 (`DEHNQVY` — Middle, Bag: 36)

- **Played:** `I5 Q(I)` (11, lv `DEHNVY`) — Macondo: 🟡 Small (2.8%, -9.7 eq) | MAGPIE: 🟠 Medium (5.8%)
- **Optimal:** `N12 VEND` (20, lv `HQY`)
- **Coaching:** Both engines prefer N12 VEND over I5 Q(I), as dropping the Q for 11 points destroys scoring potential.

<details>
<summary>Board on Turn 7 — Optimal (Macondo & MAGPIE): <code>N12 VEND</code> (20) | Rack: <code>DEHNQVY</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

![Turn 7 Board: N12 VEND](./boards/turn-07-N12-VEND.svg)

</details>

### Turn 8 (`ADEHNVY` — Middle, Bag: 32 | Clock: 7:58)

- **Played:** `2A YEH` (35, lv `ADNV`) — Macondo: 🟠 Medium (3.2%, -5.8 eq) | MAGPIE: 🟠 Medium (4.1%)
- **Optimal (Macondo):** `13E NAVY` (23, lv `DEH`)
- **Optimal (MAGPIE):** `H11 (E)VADE` (39, lv `HNY`)
- **Coaching:** Macondo prefers 13E NAVY, whereas MAGPIE likes H11 (E)VADE; 2A YEH was a medium error in both evaluations.

<details>
<summary>Boards on Turn 8 — Macondo: <code>13E NAVY</code> (23) | MAGPIE: <code>H11 (E)VADE</code> (39) | Rack: <code>ADEHNVY</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

**Macondo Optimal:** `13E NAVY` (23)

![Turn 8 Board (Macondo): 13E NAVY](./boards/turn-08-13E-NAVY.svg)

**MAGPIE Optimal:** `H11 (E)VADE` (39)

![Turn 8 Board (MAGPIE): H11 (E)VADE](./boards/turn-08-H11-EVADE.svg)

</details>

### Turn 9 (`ADLNORV` — Middle, Bag: 28 | Clock: 6:01)

- **Played:** `1A (O)RAD` (22, lv `LNOV`) — Macondo: 🟡 Small (0.4%, -1.1 eq) | MAGPIE: 🟡 Small (1.3%, +2.1 eq)
- **Optimal:** `1A (O)RAL` (20, lv `DNOV`)
- **Coaching:** Both engines show close agreement between 1A (O)RAD and 1A (O)RAL, making this a minor preference choice.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>1A (O)RAL</code> (20) | Rack: <code>ADLNORV</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: 1A (O)RAL](./boards/turn-09-1A-ORAL.svg)

</details>

### Turn 10 (`?GLNOTV` — Middle, Bag: 23 | Clock: 5:02)

- **Played:** `N6 GO` (11, lv `?LNTV`) — Macondo: 🟡 Small (0.7%, -11.7 eq) | MAGPIE: 🟡 Small (1.6%, -9.8 eq)
- **Optimal (Macondo):** `N6 GON(IF)` (19, lv `?LTV`)
- **Optimal (MAGPIE):** `13A VOLT` (20, lv `?GN`)
- **Coaching:** Macondo favors N6 GON(IF) and MAGPIE prefers 13A VOLT, making N6 GO a slight loss in equity and tempo.

<details>
<summary>Boards on Turn 10 — Macondo: <code>N6 GON(IF)</code> (19) | MAGPIE: <code>13A VOLT</code> (20) | Rack: <code>?GLNOTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `N6 GON(IF)` (19)

![Turn 10 Board (Macondo): N6 GON(IF)](./boards/turn-10-N6-GONIF.svg)

**MAGPIE Optimal:** `13A VOLT` (20)

![Turn 10 Board (MAGPIE): 13A VOLT](./boards/turn-10-13A-VOLT.svg)

</details>

### Turn 11 (`?HLNTUV` — Middle, Bag: 18 | Clock: 4:43)

- **Played:** `13C NTH` (26, lv `?LUV`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.3%)
- **Optimal (Macondo):** `13C NTH` (26, lv `?LUV`)
- **Optimal (MAGPIE):** `L3 LUV` (19, lv `?HNT`)
- **Coaching:** Macondo rates 13C NTH as optimal, while MAGPIE prefers L3 LUV; NTH successfully retains the blank and strong-failing low tiles.

<details>
<summary>Boards on Turn 11 — Macondo: <code>13C NTH</code> (26) | MAGPIE: <code>L3 LUV</code> (19) | Rack: <code>?HLNTUV</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `13C NTH` (26)

![Turn 11 Board (Macondo): 13C NTH](./boards/turn-11-13C-NTH.svg)

**MAGPIE Optimal:** `L3 LUV` (19)

![Turn 11 Board (MAGPIE): L3 LUV](./boards/turn-11-L3-LUV.svg)

</details>

### Turn 12 (`?LNUUVV` — Middle, Bag: 11 | Clock: 3:45)

- **Played:** `(exch LVVUU)` (0) — Macondo: 🟡 Small (0.4%) | MAGPIE: 🟡 Small (1.4%)
- **Optimal (Macondo):** `3G ULVa` (12, lv `NUV`)
- **Optimal (MAGPIE):** `(exch LUUV)` (0, lv `?NV`)
- **Coaching:** Facing an awkward duplicate-heavy rack, the player opted for (exch LVVUU), which both engines treat as a small inaccuracy compared to keeping better balance.

<details>
<summary>Boards on Turn 12 — Macondo: <code>3G ULVa</code> (12) | MAGPIE: <code>(exch LUUV)</code> (0) | Rack: <code>?LNUUVV</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

**Macondo Optimal:** `3G ULVa` (12)

![Turn 12 Board (Macondo): 3G ULVa](./boards/turn-12-3G-ULVa.svg)

**MAGPIE Optimal:** `(exch LUUV)` (0)

![Turn 12 Board (MAGPIE): (exch LUUV)](./boards/turn-12-exch-LUUV.svg)

</details>

### Turn 13 (`?AEILNO` — Middle, Bag: 10 | Clock: ⏱️ 2:06)

- **Played:** `10C ALON(G)` (32, lv `?EI`) — ✅ Optimal
- **Optimal:** `10C ALON(G)` (32, lv `?EI`)
- **Coaching:** Both engines agree 10C ALON(G) is optimal, executed right as the clock dipped into time trouble at 2:06.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>10C ALON(G)</code> (32) | Rack: <code>?AEILNO</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: 10C ALON(G)](./boards/turn-13-10C-ALONG.svg)

</details>

### Turn 14 (`?AEISVV` — EarlyPE, Bag: 2)

- **Played:** `1I SAVVIE(R)` (17, lv `?`) — Macondo: ❌ Large (+53 pts, -52.6 eq) | MAGPIE: ✅ Optimal
- **Optimal:** `C9 V(AR)` (10, lv `?AEISV`)
- **Coaching:** Both engines flag 1I SAVVIE(R) as a massive strategic divergence from C9 V(AR), severely disrupting pre-endgame equity.

<details>
<summary>Board on Turn 14 — Optimal (Macondo & MAGPIE): <code>C9 V(AR)</code> (10) | Rack: <code>?AEISVV</code></summary>

[Shareable position (no moves shown)](./boards/turn-14-position.svg)

![Turn 14 Board: C9 V(AR)](./boards/turn-14-C9-VAR.svg)

</details>

### Turn 15 (`?GT` — Endgame, Bag: 0)

- **Played:** `7D TeG` (22) — ✅ Optimal
- **Optimal:** `7D TeG` (22)
- **Coaching:** Both engines confirm 7D TeG is the optimal endgame closure using the remaining tiles.

<details>
<summary>Board on Turn 15 — Optimal (Macondo & MAGPIE): <code>7D TeG</code> (22) | Rack: <code>?GT</code></summary>

[Shareable position (no moves shown)](./boards/turn-15-position.svg)

![Turn 15 Board: 7D TeG](./boards/turn-15-7D-TeG.svg)

</details>
