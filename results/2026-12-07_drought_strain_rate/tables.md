# Tables (written by scripts/bio/drought_strain_rate.py stats)

## Windows per set and condition (fit ok / all)

| trials | condition | A | B | C |
| :-- | :-- | --: | --: | --: |
| drought | control | 272 / 272 | 289 / 293 | 17 / 21 |
| drought | mannitol | 288 / 292 | 314 / 322 | 26 / 30 |
| recovery | control | 96 / 96 | 103 / 105 | 7 / 9 |
| recovery | control then control | 42 / 42 | 48 / 48 | 6 / 6 |
| recovery | mannitol then control | 273 / 273 | 290 / 292 | 17 / 19 |
| recovery | mannitol then mannitol | 51 / 61 | 56 / 68 | 5 / 7 |

## Roots per set and condition (with at least one successful fit)

| trials | condition | A | B | C |
| :-- | :-- | --: | --: | --: |
| drought | control | 26 | 26 | 10 |
| drought | mannitol | 29 | 29 | 14 |
| recovery | control | 9 | 9 | 4 |
| recovery | control then control | 6 | 6 | 3 |
| recovery | mannitol then control | 25 | 25 | 11 |
| recovery | mannitol then mannitol | 5 | 5 | 3 |

## Failed fits by reason

| set | reason | windows |
| :-- | :-- | --: |
| A | c outside span | 1 |
| A | c outside span; r2 | 8 |
| A | no convergence; r2 | 1 |
| A | r2 | 4 |
| B | c outside span | 10 |
| B | c outside span; r2 | 9 |
| B | no convergence; r2 | 1 |
| B | points | 1 |
| B | r2 | 7 |
| C | c outside span | 9 |
| C | c outside span; r2 | 1 |
| C | points | 1 |
| C | r2 | 3 |

## Windows left out of every set

| reason | windows |
| :-- | --: |
| declined by rule (closure not computable) | 58 |
| no base track (paused) | 3 |

## drought: treated minus reference, root means, 95 % bootstrap CI

| param | unit | set | roots (treated, ref) | treated | reference | difference | 95 % CI |
| :-- | :-- | :-- | :-- | --: | --: | --: | :-- |
| c | um | A | 29, 26 | 587 | 710 | -123 | [-170, -75.4] |
| c | um | B | 29, 26 | 591 | 708 | -117 | [-165, -69.5] |
| c | um | C | 14, 10 | 617 | 775 | -158 | [-330, 42.2] |
| peak | %/h | A | 29, 26 | 28.4 | 33 | -4.55 | [-7.03, -2.03] |
| peak | %/h | B | 29, 26 | 27.9 | 33 | -5.1 | [-7.54, -2.58] |
| peak | %/h | C | 14, 10 | 23 | 35.2 | -12.2 | [-17.5, -6.56] |
| a | um/h | A | 29, 26 | 143 | 220 | -77.4 | [-108, -46.5] |
| a | um/h | B | 29, 26 | 143 | 224 | -81.3 | [-111, -51.2] |
| a | um/h | C | 14, 10 | 141 | 310 | -169 | [-223, -119] |
| zone | um | A | 29, 26 | 133 | 168 | -35 | [-57.4, -9.01] |
| zone | um | B | 29, 26 | 138 | 173 | -35 | [-59.2, -8.97] |
| zone | um | C | 14, 10 | 183 | 244 | -60.6 | [-124, -3.68] |

Shift from A to B (B minus A): estimate, CI low, CI high

| param | estimate | CI low | CI high |
| :-- | --: | --: | --: |
| c | 5.29 | 4.77 | 5.93 |
| peak | -0.546 | -0.507 | -0.551 |
| a | -3.94 | -2.6 | -4.75 |
| zone | -0.059 | -1.79 | 0.0454 |

## recovery_0727_mtc: treated minus reference, root means, 95 % bootstrap CI

| param | unit | set | roots (treated, ref) | treated | reference | difference | 95 % CI |
| :-- | :-- | :-- | :-- | --: | --: | --: | :-- |
| c | um | A | 13, 6 | 654 | 910 | -256 | [-329, -176] |
| c | um | B | 13, 6 | 658 | 886 | -228 | [-305, -151] |
| c | um | C | 5, 3 | 819 | 690 | 129 | [-187, 586] |
| peak | %/h | A | 13, 6 | 27.5 | 35.1 | -7.58 | [-9.29, -5.95] |
| peak | %/h | B | 13, 6 | 27.3 | 34.9 | -7.62 | [-9.12, -6.22] |
| peak | %/h | C | 5, 3 | 21.8 | 32.9 | -11.1 | [-19.4, -3.64] |
| a | um/h | A | 13, 6 | 172 | 282 | -111 | [-154, -65.7] |
| a | um/h | B | 13, 6 | 172 | 281 | -109 | [-155, -62.3] |
| a | um/h | C | 5, 3 | 180 | 251 | -71.1 | [-185, 27] |
| zone | um | A | 13, 6 | 159 | 204 | -45.2 | [-74.2, -14.5] |
| zone | um | B | 13, 6 | 162 | 208 | -46.3 | [-80.9, -11.2] |
| zone | um | C | 5, 3 | 228 | 227 | 0.902 | [-159, 121] |

Shift from A to B (B minus A): estimate, CI low, CI high

| param | estimate | CI low | CI high |
| :-- | --: | --: | --: |
| c | 27.5 | 23.3 | 24.5 |
| peak | -0.0398 | 0.165 | -0.27 |
| a | 1.51 | -0.962 | 3.37 |
| zone | -1.09 | -6.73 | 3.37 |

## recovery_0727_mtm: treated minus reference, root means, 95 % bootstrap CI

| param | unit | set | roots (treated, ref) | treated | reference | difference | 95 % CI |
| :-- | :-- | :-- | :-- | --: | --: | --: | :-- |
| c | um | A | 5, 6 | 697 | 910 | -214 | [-288, -132] |
| c | um | B | 5, 6 | 683 | 886 | -204 | [-283, -123] |
| c | um | C | 3, 3 | 548 | 690 | -142 | [-198, -87.9] |
| peak | %/h | A | 5, 6 | 25.5 | 35.1 | -9.6 | [-11.3, -7.93] |
| peak | %/h | B | 5, 6 | 24.9 | 34.9 | -9.98 | [-11.4, -8.73] |
| peak | %/h | C | 3, 3 | 20.8 | 32.9 | -12.1 | [-14.9, -8.64] |
| a | um/h | A | 5, 6 | 160 | 282 | -122 | [-166, -77.8] |
| a | um/h | B | 5, 6 | 160 | 281 | -121 | [-167, -74.5] |
| a | um/h | C | 3, 3 | 153 | 251 | -98 | [-198, -22.4] |
| zone | um | A | 5, 6 | 158 | 204 | -46.6 | [-73.3, -18] |
| zone | um | B | 5, 6 | 165 | 208 | -42.8 | [-76.8, -8.74] |
| zone | um | C | 3, 3 | 215 | 227 | -12.1 | [-171, 108] |

Shift from A to B (B minus A): estimate, CI low, CI high

| param | estimate | CI low | CI high |
| :-- | --: | --: | --: |
| c | 9.96 | 5.21 | 8.94 |
| peak | -0.381 | -0.0811 | -0.802 |
| a | 1.3 | -0.845 | 3.35 |
| zone | 3.79 | -3.5 | 9.3 |

## recovery_0721_mtc: treated minus reference, root means, 95 % bootstrap CI

| param | unit | set | roots (treated, ref) | treated | reference | difference | 95 % CI |
| :-- | :-- | :-- | :-- | --: | --: | --: | :-- |
| c | um | A | 12, 9 | 616 | 789 | -173 | [-236, -100] |
| c | um | B | 12, 9 | 618 | 790 | -172 | [-234, -99.7] |
| c | um | C | 6, 4 | 626 | 733 | -106 | [-254, 45.9] |
| peak | %/h | A | 12, 9 | 28 | 35.7 | -7.65 | [-9.41, -5.89] |
| peak | %/h | B | 12, 9 | 27.9 | 35.5 | -7.61 | [-9.3, -5.86] |
| peak | %/h | C | 6, 4 | 26.6 | 32 | -5.37 | [-10.5, -0.391] |
| a | um/h | A | 12, 9 | 157 | 256 | -99.3 | [-130, -66.3] |
| a | um/h | B | 12, 9 | 161 | 259 | -98.6 | [-131, -64.8] |
| a | um/h | C | 6, 4 | 189 | 262 | -73.4 | [-172, 12.8] |
| zone | um | A | 12, 9 | 139 | 181 | -42 | [-60.2, -21.6] |
| zone | um | B | 12, 9 | 145 | 185 | -40.6 | [-61.1, -19.3] |
| zone | um | C | 6, 4 | 196 | 221 | -25.1 | [-122, 76.5] |

Shift from A to B (B minus A): estimate, CI low, CI high

| param | estimate | CI low | CI high |
| :-- | --: | --: | --: |
| c | 1.03 | 1.95 | 0.535 |
| peak | 0.0414 | 0.104 | 0.0279 |
| a | 0.65 | -0.929 | 1.47 |
| zone | 1.43 | -0.849 | 2.33 |
