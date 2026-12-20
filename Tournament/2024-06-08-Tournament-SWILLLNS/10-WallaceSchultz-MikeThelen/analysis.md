# Scrabble Game Analysis: Wallace Schultz vs. Mike Thelen

- **Final Score:** Wallace Schultz 486 – Mike Thelen 364
- **Lexicon:** `NWL23`
- **Individual Engine Reports:** [Macondo (`v0.15.0-rc.3-241-gb2e9826c`)](./analysis/macondo.md) · [MAGPIE](./analysis/magpie.md)

## Engine Summary

| Engine | Player | Turns | Optimal | Avg Win% Loss | Mistakes (S/M/L) | Mistake Index | Est. ELO | Available Bingos |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Macondo | MikeThelen | 13 | 2 | 3.6% | 6/3/2 | 4.70 | 1587 | 2 |
| MAGPIE | MikeThelen | 13 | 1 | 3.0% | 6/2/2 | 4.20 | - | - |

## Final Board

![Final Board](./boards/final.svg)

## Turn-by-Turn Engine Breakdown

| Turn | Phase (Bag) | Rack | Played | Macondo | MAGPIE | Clock |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| 1 | Early (83) | `AEEGINO` | `9G AGE` (22, lv `EINO`) | 🟡 Small: `7F GONE` (22, 2.4%) | 🟡 Small: `7F GONIA` (23, 0.9%) | 23:52 |
| 2 | Early (73) | `EIINOOT` | `H8 (AG)IO` (5, lv `EINOT`) | 🟡 Small: `K2 OI` (8, 1.6%) | 🟡 Small: `2J (P)OTION` (16, 2.2%) | 21:50 |
| 3 | Early (69) | `DEINOTU` | `6G OUT(L)INED` (63) | ✅ Optimal | ✅ Optimal | - |
| 4 | Early (55) | `DEEJMNU` | `3G UNJ(A)M` (27, lv `DEE`) | 🟠 Medium: `3J (A)DJU(R)E` (40, 4.8%) | ❌ Large: `3J (A)DJU(R)E` (40, 7.0%) | - |
| 5 | Middle (48) | `DEEEILR` | `H1 RE(N)D` (21, lv `EEIL`) | 🟡 Small: `H1 LI(N)E` (15, 1.2%) | 🟡 Small: `H1 LI(N)E` (15, 2.0%) | 15:29 |
| 6 | Middle (39) | `?EEILVY` | `5A wEEVILY` (79) | 🟠 Medium: `C7 VEIlE(D)LY` (88, 4.9%) | 🟡 Small: `C7 VEIlE(D)LY` (88, 2.9%) | 14:33 |
| 7 | Middle (32) | `HILNPRV` | `1L PI(S)H` (36, lv `LNRV`) | ✅ Optimal | 🟡 Small: `1L HI(S)N` (33, 1.4%) | - |
| 8 | Middle (26) | `ABELNRV` | `L8 (Z)EBRA` (32, lv `LNV`) | ❌ Large: `10G B(I)N` (20, 8.0%) | ❌ Large: `10G B(I)N` (20, 12.4%) | 9:58 |
| 9 | Middle (19) | `ALNQRTV` | `11K T(R)ANQ` (28, lv `LRV`) | ❌ Large: `O11 TRANQ` (51, 11.2%) | 🟠 Medium: `O11 TRANQ` (51, 4.7%) | 8:34 |
| 10 | Middle (11) | `CFLRTVW` | `3A C(U)RF` (18, lv `LTVW`) | 🟠 Medium: `9K F(E)W` (22, 3.5%) | 🟠 Medium: `E3 FL(I)C` (9, 3.6%) | 7:46 |
| 11 | EarlyPE (4) | `HILNTVW` | `E4 W(I)TH` (10, lv `ILNV`) | 🟡 Small: `5L WH(I)T` (21, 1.8%) | 🟡 Small: `5L WH(I)N` (21, 1.7%) | - |
| 12 | Endgame (0) | `ILLNNOV` | `14M NIL` (16, lv `LNOV`) | 🟡 Small: `14M NO` (14, +7 pts) | 🟡 Suboptimal: `14M NO` (14, +8 pts) | ⏱️ 2:12 |
| 13 | Endgame (0) | `LNOV` | `C7 L(U)V` (11, lv `NO`) | 🟡 Small: `C7 V(U)LN` (12, +3 pts) | 🟡 Suboptimal: `C7 V(U)LN` (12, +3 pts) | - |

---

## High-Level Summary

Wallace Schultz defeated Mike Thelen 486-364 in a game featuring multiple medium and large engine-flagged inaccuracies from Thelen. Despite securing a comfortable final margin, Thelen accumulated an average win probability loss of 3.0% to 3.6% across 13 turns, with a mistake index peaking at 4.70 in Macondo. Costly execution errors centered around awkward power-tile management, suboptimal board placements, and endgame tile-dumping sequences.

## Key Mistake Patterns & Top Takeaways

1. Prioritize flexible leave retention over immediate minor scoring when holding heavy or low-probability letters like J and Z.
2. Calculate endgame point differentials carefully to avoid dumping scoring tiles prematurely or leaving suboptimal residual letters.
3. Monitor clock pressure during midgame transitions to prevent compounding equity losses on complex tactical plays.

## Clock & Time-Trouble Review

Thelen managed the clock adequately for the majority of the game, entering time trouble (under three minutes) only by turn 12 with 2:12 remaining. No catastrophic clock-induced blunders occurred prior to reaching the endgame phase.

## Turn-by-Turn Coaching Notes

### Turn 1 (`AEEGINO` — Early, Bag: 83 | Clock: 23:52)

- **Played:** `9G AGE` (22, lv `EINO`) — Macondo: 🟡 Small (2.4%, -5.6 eq) | MAGPIE: 🟡 Small (0.9%, -2.6 eq)
- **Optimal (Macondo):** `7F GONE` (22, lv `AEI`)
- **Optimal (MAGPIE):** `7F GONIA` (23, lv `EE`)
- **Coaching:** Macondo and MAGPIE diverge on the optimal opening setup, with Macondo preferring 7F GONE for an AEI leave while MAGPIE favors 7F GONIA for an EE leave; 9G AGE is a small concession.

<details>
<summary>Boards on Turn 1 — Macondo: <code>7F GONE</code> (22) | MAGPIE: <code>7F GONIA</code> (23) | Rack: <code>AEEGINO</code></summary>

[Shareable position (no moves shown)](./boards/turn-01-position.svg)

**Macondo Optimal:** `7F GONE` (22)

![Turn 1 Board (Macondo): 7F GONE](./boards/turn-01-7F-GONE.svg)

**MAGPIE Optimal:** `7F GONIA` (23)

![Turn 1 Board (MAGPIE): 7F GONIA](./boards/turn-01-7F-GONIA.svg)

</details>

### Turn 2 (`EIINOOT` — Early, Bag: 73 | Clock: 21:50)

- **Played:** `H8 (AG)IO` (5, lv `EINOT`) — Macondo: 🟡 Small (1.6%, -6.4 eq) | MAGPIE: 🟡 Small (2.2%)
- **Optimal (Macondo):** `K2 OI` (8, lv `EINOT`)
- **Optimal (MAGPIE):** `2J (P)OTION` (16, lv `EI`)
- **Coaching:** H8 (AG)IO sacrifices scoring tempo for retention, with Macondo and MAGPIE both suggesting alternative placements like 2J (P)OTION to maximize early board equity.

<details>
<summary>Boards on Turn 2 — Macondo: <code>K2 OI</code> (8) | MAGPIE: <code>2J (P)OTION</code> (16) | Rack: <code>EIINOOT</code></summary>

[Shareable position (no moves shown)](./boards/turn-02-position.svg)

**Macondo Optimal:** `K2 OI` (8)

![Turn 2 Board (Macondo): K2 OI](./boards/turn-02-K2-OI.svg)

**MAGPIE Optimal:** `2J (P)OTION` (16)

![Turn 2 Board (MAGPIE): 2J (P)OTION](./boards/turn-02-2J-POTION.svg)

</details>

### Turn 3 (`DEINOTU` — Early, Bag: 69)

- **Played:** `6G OUT(L)INED` (63) — ✅ Optimal
- **Optimal:** `6G OUT(L)INED` (63)
- **Coaching:** Both engines agree that 6G OUT(L)INED is the optimal bingo, immediately clearing the rack for maximum score and zero equity loss.

<details>
<summary>Board on Turn 3 — Optimal (Macondo & MAGPIE): <code>6G OUT(L)INED</code> (63) | Rack: <code>DEINOTU</code></summary>

[Shareable position (no moves shown)](./boards/turn-03-position.svg)

![Turn 3 Board: 6G OUT(L)INED](./boards/turn-03-6G-OUTLINED.svg)

</details>

### Turn 4 (`DEEJMNU` — Early, Bag: 55)

- **Played:** `3G UNJ(A)M` (27, lv `DEE`) — Macondo: 🟠 Medium (4.8%, -14.2 eq) | MAGPIE: ❌ Large (7.0%)
- **Optimal:** `3J (A)DJU(R)E` (40, lv `EMN`)
- **Coaching:** 3G UNJ(A)M incurs a significant penalty, with both engines favoring 3J (A)DJU(R)E for higher scoring and superior leave preservation.

<details>
<summary>Board on Turn 4 — Optimal (Macondo & MAGPIE): <code>3J (A)DJU(R)E</code> (40) | Rack: <code>DEEJMNU</code></summary>

[Shareable position (no moves shown)](./boards/turn-04-position.svg)

![Turn 4 Board: 3J (A)DJU(R)E](./boards/turn-04-3J-ADJURE.svg)

</details>

### Turn 5 (`DEEEILR` — Middle, Bag: 48 | Clock: 15:29)

- **Played:** `H1 RE(N)D` (21, lv `EEIL`) — Macondo: 🟡 Small (1.2%, -10.9 eq) | MAGPIE: 🟡 Small (2.0%)
- **Optimal:** `H1 LI(N)E` (15, lv `DEER`)
- **Coaching:** H1 RE(N)D is a small inaccuracy acknowledged by both engines, which preferred 1H LI(N)E to retain a superior DEER leave.

<details>
<summary>Board on Turn 5 — Optimal (Macondo & MAGPIE): <code>H1 LI(N)E</code> (15) | Rack: <code>DEEEILR</code></summary>

[Shareable position (no moves shown)](./boards/turn-05-position.svg)

![Turn 5 Board: H1 LI(N)E](./boards/turn-05-H1-LINE.svg)

</details>

### Turn 6 (`?EEILVY` — Middle, Bag: 39 | Clock: 14:33)

- **Played:** `5A wEEVILY` (79) — Macondo: 🟠 Medium (4.9%, -13.1 eq) | MAGPIE: 🟡 Small (2.9%, -10.3 eq)
- **Optimal:** `C7 VEIlE(D)LY` (88)
- **Coaching:** 5A wEEVILY successfully plays out the blank and heavy vowels, though both engines note that C7 VEIlE(D)LY yielded superior equity and scoring.

<details>
<summary>Board on Turn 6 — Optimal (Macondo & MAGPIE): <code>C7 VEIlE(D)LY</code> (88) | Rack: <code>?EEILVY</code></summary>

[Shareable position (no moves shown)](./boards/turn-06-position.svg)

![Turn 6 Board: C7 VEIlE(D)LY](./boards/turn-06-C7-VEIlEDLY.svg)

</details>

### Turn 7 (`HILNPRV` — Middle, Bag: 32)

- **Played:** `1L PI(S)H` (36, lv `LNRV`) — Macondo: ✅ Optimal | MAGPIE: 🟡 Small (1.4%, -2.5 eq)
- **Optimal (Macondo):** `1L PI(S)H` (36, lv `LNRV`)
- **Optimal (MAGPIE):** `1L HI(S)N` (33, lv `LPRV`)
- **Coaching:** 1L PI(S)H is recognized as optimal by Macondo, while MAGPIE prefers 1L HI(S)N for a slightly different consonant-vowel balance.

<details>
<summary>Boards on Turn 7 — Macondo: <code>1L PI(S)H</code> (36) | MAGPIE: <code>1L HI(S)N</code> (33) | Rack: <code>HILNPRV</code></summary>

[Shareable position (no moves shown)](./boards/turn-07-position.svg)

**Macondo Optimal:** `1L PI(S)H` (36)

![Turn 7 Board (Macondo): 1L PI(S)H](./boards/turn-07-1L-PISH.svg)

**MAGPIE Optimal:** `1L HI(S)N` (33)

![Turn 7 Board (MAGPIE): 1L HI(S)N](./boards/turn-07-1L-HISN.svg)

</details>

### Turn 8 (`ABELNRV` — Middle, Bag: 26 | Clock: 9:58)

- **Played:** `L8 (Z)EBRA` (32, lv `LNV`) — Macondo: ❌ Large (8.0%, -13.0 eq) | MAGPIE: ❌ Large (12.4%)
- **Optimal:** `10G B(I)N` (20, lv `AELRV`)
- **Coaching:** L8 (Z)EBRA triggers a large engine penalty, with both sources strongly preferring 10G B(I)N to preserve better defensive and offensive flexibility.

<details>
<summary>Board on Turn 8 — Optimal (Macondo & MAGPIE): <code>10G B(I)N</code> (20) | Rack: <code>ABELNRV</code></summary>

[Shareable position (no moves shown)](./boards/turn-08-position.svg)

![Turn 8 Board: 10G B(I)N](./boards/turn-08-10G-BIN.svg)

</details>

### Turn 9 (`ALNQRTV` — Middle, Bag: 19 | Clock: 8:34)

- **Played:** `11K T(R)ANQ` (28, lv `LRV`) — Macondo: ❌ Large (11.2%, -25.7 eq) | MAGPIE: 🟠 Medium (4.7%, -20.7 eq)
- **Optimal:** `O11 TRANQ` (51, lv `LV`)
- **Coaching:** 11K T(R)ANQ plays safely but surrenders significant equity compared to the engine-preferred O11 TRANQ line.

<details>
<summary>Board on Turn 9 — Optimal (Macondo & MAGPIE): <code>O11 TRANQ</code> (51) | Rack: <code>ALNQRTV</code></summary>

[Shareable position (no moves shown)](./boards/turn-09-position.svg)

![Turn 9 Board: O11 TRANQ](./boards/turn-09-O11-TRANQ.svg)

</details>

### Turn 10 (`CFLRTVW` — Middle, Bag: 11 | Clock: 7:46)

- **Played:** `3A C(U)RF` (18, lv `LTVW`) — Macondo: 🟠 Medium (3.5%, -13.0 eq) | MAGPIE: 🟠 Medium (3.6%)
- **Optimal (Macondo):** `9K F(E)W` (22, lv `CLRTV`)
- **Optimal (MAGPIE):** `E3 FL(I)C` (9, lv `RTVW`)
- **Coaching:** The engines split on alternatives, with Macondo favoring 9K F(E)W and MAGPIE suggesting E3 FL(I)C over the played 3A C(U)RF.

<details>
<summary>Boards on Turn 10 — Macondo: <code>9K F(E)W</code> (22) | MAGPIE: <code>E3 FL(I)C</code> (9) | Rack: <code>CFLRTVW</code></summary>

[Shareable position (no moves shown)](./boards/turn-10-position.svg)

**Macondo Optimal:** `9K F(E)W` (22)

![Turn 10 Board (Macondo): 9K F(E)W](./boards/turn-10-9K-FEW.svg)

**MAGPIE Optimal:** `E3 FL(I)C` (9)

![Turn 10 Board (MAGPIE): E3 FL(I)C](./boards/turn-10-E3-FLIC.svg)

</details>

### Turn 11 (`HILNTVW` — EarlyPE, Bag: 4)

- **Played:** `E4 W(I)TH` (10, lv `ILNV`) — Macondo: 🟡 Small (1.8%, -13.1 eq) | MAGPIE: 🟡 Small (1.7%)
- **Optimal (Macondo):** `5L WH(I)T` (21, lv `ILNV`)
- **Optimal (MAGPIE):** `5L WH(I)N` (21, lv `ILTV`)
- **Coaching:** E4 W(I)TH maintains an acceptable pre-endgame posture, though both engines marginal preference points toward cleaner parallel rack setups like 5L WH(I)T or 5L WH(I)N.

<details>
<summary>Boards on Turn 11 — Macondo: <code>5L WH(I)T</code> (21) | MAGPIE: <code>5L WH(I)N</code> (21) | Rack: <code>HILNTVW</code></summary>

[Shareable position (no moves shown)](./boards/turn-11-position.svg)

**Macondo Optimal:** `5L WH(I)T` (21)

![Turn 11 Board (Macondo): 5L WH(I)T](./boards/turn-11-5L-WHIT.svg)

**MAGPIE Optimal:** `5L WH(I)N` (21)

![Turn 11 Board (MAGPIE): 5L WH(I)N](./boards/turn-11-5L-WHIN.svg)

</details>

### Turn 12 (`ILLNNOV` — Endgame, Bag: 0 | Clock: ⏱️ 2:12)

- **Played:** `14M NIL` (16, lv `LNOV`) — Macondo: 🟡 Small (+7 pts) | MAGPIE: 🟡 Suboptimal (+8 pts, -8.0 eq)
- **Optimal:** `14M NO` (14, lv `ILLNV`)
- **Coaching:** Entering the endgame under time pressure with 2:12 remaining, 14M NIL is flagged by both engines as slightly suboptimal compared to 14M NO.

<details>
<summary>Board on Turn 12 — Optimal (Macondo & MAGPIE): <code>14M NO</code> (14) | Rack: <code>ILLNNOV</code></summary>

[Shareable position (no moves shown)](./boards/turn-12-position.svg)

![Turn 12 Board: 14M NO](./boards/turn-12-14M-NO.svg)

</details>

### Turn 13 (`LNOV` — Endgame, Bag: 0)

- **Played:** `C7 L(U)V` (11, lv `NO`) — Macondo: 🟡 Small (+3 pts) | MAGPIE: 🟡 Suboptimal (+3 pts, -3.0 eq)
- **Optimal:** `C7 V(U)LN` (12, lv `O`)
- **Coaching:** C7 L(U)V concludes the game, with both Macondo and MAGPIE identifying 12-point variations such as C7 V(U)LN as marginally better conversion paths.

<details>
<summary>Board on Turn 13 — Optimal (Macondo & MAGPIE): <code>C7 V(U)LN</code> (12) | Rack: <code>LNOV</code></summary>

[Shareable position (no moves shown)](./boards/turn-13-position.svg)

![Turn 13 Board: C7 V(U)LN](./boards/turn-13-C7-VULN.svg)

</details>
