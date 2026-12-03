# Supplementary Material 3. Worked example: 3GC plus aminoglycoside (R2), AT 2025 (point estimates)

Step 1. Pathogen shares w_k = n_k / sum n (largest tested count per pathogen):

| Pathogen | n_k | w_k |
|---|---|---|
| ECO | 5857 | 0.4278 |
| KPN | 1679 | 0.1226 |
| PAE | 820 | 0.0599 |
| ACI | 94 | 0.0069 |
| SAU | 2943 | 0.2149 |
| SPN | 731 | 0.0534 |
| EFA | 973 | 0.0711 |
| EFM | 595 | 0.0435 |

Step 2. Resistance proportions (R/N) for the agents of R2:

| Pathogen | 3GC R/N | AG R/N | combined (3GC+FQ+AG) R/N |
|---|---|---|---|
| ECO | 640/5857 = 0.1093 | 325/5025 = 0.0647 | 118/4675 = 0.0252 |
| KPN | 214/1679 = 0.1275 | 62/1415 = 0.0438 | 35/1301 = 0.0269 |

Step 3. Pathogen-level coverage:

- ECO: joint resistance in [max(0, a+b-1, m), min(a, b)] = [0.0252, 0.0647]; coverage q in [0.9353, 0.9748]; independence gives 1 - ab = 0.9929
- KPN: joint resistance in [max(0, a+b-1, m), min(a, b)] = [0.0269, 0.0438]; coverage q in [0.9562, 0.9731]; independence gives 1 - ab = 0.9944
- PAE: 3GC intrinsically inactive, so q = 1 - R(AG) = 0.9853
- ACI: 3GC intrinsically inactive, so q = 1 - R(AG) = 0.8955
- SAU: q = 1 - R(MRSA) = 0.9548 (aminoglycoside not counted)
- SPN: q in [1 - R(penicillin), 1] = [0.9772, 1]
- EFA, EFM: not covered by 3GC or aminoglycoside (q = 0)

Step 4. Coverage bounds: L = sum w_k q_k(lower) = 0.8399; U = 0.8601.
The published estimates use posterior medians of 4,000 Monte Carlo draws and differ slightly from these point values.

A template for any country-year is provided as supplementary/SM3_template.csv (one row per pathogen; columns as in Step 2).
