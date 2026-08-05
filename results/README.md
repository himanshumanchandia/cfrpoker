# Measured convergence

Benchmark measured in December 2026.

Leduc tree: 2040 nodes, 288 information sets. Fractions are exact over the finite chance distribution up to floating-point arithmetic.

| Iterations | Vanilla CFR exploitability | CFR+ exploitability | Vanilla seconds | CFR+ seconds |
|---:|---:|---:|---:|---:|
| 100 | 0.17303431 | 0.01341599 | 0.086 | 0.161 |
| 500 | 0.05583653 | 0.00090825 | 0.419 | 0.760 |
| 1,000 | 0.03981333 | 0.00024494 | 0.830 | 1.487 |
| 2,000 | 0.02785529 | 0.00008108 | 1.645 | 2.949 |
| 5,000 | 0.01565744 | 0.00001347 | 4.162 | 7.380 |

CFR+ reached below 0.001 virtual chips per hand at the 500-iteration checkpoint; vanilla CFR did not reach this threshold within 5,000 iterations. This is an iteration-checkpoint comparison, not an exact wall-clock speedup claim. At 5,000 iterations CFR+ estimated game value for player 0 is -0.08560602 chips/hand.

![Log-log convergence chart](leduc.svg)

Raw measurements: [leduc.json](leduc.json). Timing excludes best-response evaluation. Results are specific to these rules and this implementation.
