# Scrabble Game Analysis: Robert Fenske vs. Mike Thelen

- **Final Score:** Robert Fenske 349 – Mike Thelen 529
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 9 | 1.0% | 3/0/1 | 1.60 | 2025 | 3 |
| MAGPIE | MikeThelen | 13 | 4 | 1.3% | 7/1/0 | 1.90 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (82) | `AEIPRSU` | `7C SPIRU(L)AE` (63) | ❌ Large: `4C UPRAISE` (78, 7.2%) | 🟠 Medium: `4C UPRAISE` (78, 5.8%) | - |
| 2 | Early (72) | `DJOORTU` | `C3 JUDO(S)` (26, lv `ORT`) | ✅ Optimal (`5K DOJO`, 32) | 🟡 Small: `5D JORU(M)` (28, 1.4%) | 21:47 |
| 3 | Early (65) | `AENORTV` | `L4 OV(E)RNEAT` (74) | ✅ Optimal | 🟡 Small: `L5 R(E)NOVATE` (74, 0.9%) | 20:38 |
| 4 | Early (56) | `AFFMOSY` | `K10 YAFF` (35, lv `MOS`) | ✅ Optimal (`K8 OFFA`, 36) | 🟡 Small: `M10 YAFF` (33, 0.8%) | 19:01 |
| 5 | Middle (49) | `DMOORSS` | `B4 DOM` (32, lv `ORSS`) | ✅ Optimal | ✅ Optimal | - |
| 6 | Middle (41) | `ORSSSTT` | `J9 ORT` (16, lv `SSST`) | 🟡 Small: `10B TROTS` (16, 2.0%) | 🟡 Small: `10A SORTS` (19, 2.4%) | 14:10 |
| 7 | Middle (38) | `CLRSSST` | `N6 CR(A)SS` (15, lv `LST`) | 🟡 Small: `N6 CL(A)STS` (16, 0.6%) | 🟡 Small: `N6 CL(A)STS` (16, 0.7%) | - |
| 8 | Middle (27) | `BELLSTW` | `A12 BETS` (37, lv `LLW`) | 🟡 Small: `12A W(i)LLET` (24, 2.3%) | 🟡 Small: `12A B(i)LLET` (20, 2.8%) | 9:04 |
| 9 | Middle (20) | `ACLLNVW` | `1L WALL` (38, lv `CNV`) | ✅ Optimal | 🟡 Small: `1L CALL` (32, 1.1%) | - |
| 10 | Middle (16) | `ACKNQTV` | `9E Q(A)T` (13, lv `ACKNV`) | ✅ Optimal (`2D NAV`, 20) | 🟡 Suboptimal: `(exch CKNQTV)` (0, 0.5%) | - |
| 11 | EarlyPE (7) | `ACKNPTV` | `1F PAK` (50, lv `CNTV`) | ✅ Optimal | ✅ Optimal | - |
| 12 | EarlyPE (2) | `CENORTV` | `15I CONVERT` (108) | ✅ Optimal | ✅ Optimal | - |
| 13 | Endgame (0) | `DU` | `M13 DU(E)` (8) | ✅ Optimal | ✅ Optimal | - |

---

## High-Level Summary

Mike Thelen lost to Robert Fenske 349-529. The game featured multiple medium and small inaccuracies across 13 turns, resulting in a Macondo mistake index of 1.60 and an estimated Elo of 2025. Costly early errors and suboptimal rack management prevented any effective comeback despite strong late-game conversions.

## Key Mistake Patterns & Top Takeaways

1. Prioritize cleaner opening bingo lines like UPRAISE over overlapping plays such as 7C SPIRU(L)AE when holding balanced, high-equity tiles.
2. Manage awkward consonant and power-tile combinations (such as ACKNQTV) by evaluating exchanges rather than forcing low-scoring dumps like 9E Q(A)T.
3. Maintain tight control over vowel-consonant distribution during the middle game to avoid dead leaves like SSST and awkward terminal dumps.

## Clock & Time-Trouble Review

Clock usage was steady through the early and middle stages, with remaining time dropping from 21:47 down to 9:04 by turn 8. No critical blunders were directly attributed to severe time trouble under three minutes.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AEIPRSU` — Early, Bag: 82)

- **Played:** `7C SPIRU(L)AE` (63) — Macondo: ❌ Large (7.2%, -18.6 eq) | MAGPIE: 🟠 Medium (5.8%, -15.4 eq)
- **Optimal:** `4C UPRAISE` (78)
- **Coaching:** Both engines prefer 4C UPRAISE for 78 points over 7C SPIRU(L)AE, making the played move a large-to-medium error that surrenders significant board equity.

<details>
<summary>Board on Turn 1 — Optimal (Macondo & MAGPIE): <code>4C UPRAISE</code> (78) | Rack: <code>AEIPRSU</code></summary>

![Turn 1 Board: 4C UPRAISE](./boards/turn-01-4C-UPRAISE.svg)

</details>

### Turn 2 (`DJOORTU` — Early, Bag: 72 | Clock: 21:47)

- **Played:** `C3 JUDO(S)` (26, lv `ORT`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.4%, -3.7 eq)
- **Optimal (Macondo):** `5K DOJO` (32, lv `RTU`)
- **Optimal (MAGPIE):** `5D JORU(M)` (28, lv `DOT`)
- **Coaching:** Macondo rates C3 JUDO(S) as optimal, whereas MAGPIE slightly prefers 5D JORU(M) for better leave flexibility.

### Turn 3 (`AENORTV` — Early, Bag: 65 | Clock: 20:38)

- **Played:** `L4 OV(E)RNEAT` (74) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.9%, -2.6 eq)
- **Optimal (Macondo):** `L4 OV(E)RNEAT` (74)
- **Optimal (MAGPIE):** `L5 R(E)NOVATE` (74)
- **Coaching:** Macondo views L4 OV(E)RNEAT as optimal, while MAGPIE marginally prefers L5 R(E)NOVATE for a minor equity gain.

### Turn 4 (`AFFMOSY` — Early, Bag: 56 | Clock: 19:01)

- **Played:** `K10 YAFF` (35, lv `MOS`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (0.8%, -0.9 eq)
- **Optimal (Macondo):** `K8 OFFA` (36, lv `MSY`)
- **Optimal (MAGPIE):** `M10 YAFF` (33, lv `MOS`)
- **Coaching:** Macondo marks K10 YAFF as optimal, while MAGPIE prefers M10 YAFF for a tiny fractional adjustment.

### Turn 5 (`DMOORSS` — Middle, Bag: 49)

- **Played:** `B4 DOM` (32, lv `ORSS`) — ✅ Optimal
- **Optimal:** `B4 DOM` (32, lv `ORSS`)
- **Coaching:** Both engines agree that B4 DOM is the optimal choice, retaining the ORSS leave.

### Turn 6 (`ORSSSTT` — Middle, Bag: 41 | Clock: 14:10)

- **Played:** `J9 ORT` (16, lv `SSST`) — Macondo: 🟡 Small (2.0%, -10.5 eq) | MAGPIE: 🟡 Small (2.4%)
- **Optimal (Macondo):** `10B TROTS` (16, lv `SS`)
- **Optimal (MAGPIE):** `10A SORTS` (19, lv `ST`)
- **Coaching:** Macondo prefers 10B TROTS and MAGPIE prefers 10A SORTS, both engines penalizing J9 ORT as a small error.

### Turn 7 (`CLRSSST` — Middle, Bag: 38)

- **Played:** `N6 CR(A)SS` (15, lv `LST`) — Macondo: 🟡 Small (0.6%, -4.8 eq) | MAGPIE: 🟡 Small (0.7%)
- **Optimal:** `N6 CL(A)STS` (16, lv `RS`)
- **Coaching:** Both engines agree that N6 CR(A)SS is a small inaccuracy compared to the slight upgrade of N6 CL(A)STS.

### Turn 8 (`BELLSTW` — Middle, Bag: 27 | Clock: 9:04)

- **Played:** `A12 BETS` (37, lv `LLW`) — Macondo: 🟡 Small (2.3%, -7.9 eq) | MAGPIE: 🟡 Small (2.8%)
- **Optimal (Macondo):** `12A W(i)LLET` (24, lv `BS`)
- **Optimal (MAGPIE):** `12A B(i)LLET` (20, lv `SW`)
- **Coaching:** Macondo leans toward 12A W(i)LLET and MAGPIE toward 12A B(i)LLET, marking A12 BETS as a small inaccuracy.

### Turn 9 (`ACLLNVW` — Middle, Bag: 20)

- **Played:** `1L WALL` (38, lv `CNV`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.1%, +7.1 eq)
- **Optimal (Macondo):** `1L WALL` (38, lv `CNV`)
- **Optimal (MAGPIE):** `1L CALL` (32, lv `NVW`)
- **Coaching:** Macondo rates 1L WALL as optimal, whereas MAGPIE prefers 1L CALL for a minor equity adjustment.

### Turn 10 (`ACKNQTV` — Middle, Bag: 16)

- **Played:** `9E Q(A)T` (13, lv `ACKNV`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Suboptimal (0.5%)
- **Optimal (Macondo):** `2D NAV` (20, lv `CKQT`)
- **Optimal (MAGPIE):** `(exch CKNQTV)` (0, lv `A`)
- **Coaching:** Macondo considers 9E Q(A)T optimal, while MAGPIE penalizes it as suboptimal and favors an exchange of CKNQTV.

### Turn 11 (`ACKNPTV` — EarlyPE, Bag: 7)

- **Played:** `1F PAK` (50, lv `CNTV`) — ✅ Optimal
- **Optimal:** `1F PAK` (50, lv `CNTV`)
- **Coaching:** Both engines agree that 1F PAK is the optimal play for 50 points.

### Turn 12 (`CENORTV` — EarlyPE, Bag: 2)

- **Played:** `15I CONVERT` (108) — ✅ Optimal
- **Optimal:** `15I CONVERT` (108)
- **Coaching:** Both engines agree that 15I CONVERT is the optimal bingo for 108 points.

### Turn 13 (`DU` — Endgame, Bag: 0)

- **Played:** `M13 DU(E)` (8) — ✅ Optimal
- **Optimal:** `M13 DU(E)` (8)
- **Coaching:** Both engines agree that M13 DU(E) is the optimal and forced endgame out play.
