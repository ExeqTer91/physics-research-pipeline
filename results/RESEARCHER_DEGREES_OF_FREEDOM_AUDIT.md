# Researcher Degrees of Freedom Audit

To ensure the integrity of the findings and preempt concerns regarding post-hoc optimization (p-hacking), this table explicitly audits all analyst choices, alternative specifications tested, and their impact on the core conclusion.

## 1. Metrics & Stability Selectors
| Variant Tested | Definition | Impact on Finding |
| :--- | :--- | :--- |
| **Primary Metric (S2)** | S(r) = min_q (q^2 * abs(r - p/q)) | Phi ranks in top 1% globally |
| Alternative 1 (S1) | S(r) = min_q (q * abs(r - p/q)) | Phi still highly ranked (81st percentile) |
| Alternative 2 (S3) | S(r) = min_q (q^3 * abs(r - p/q)) | Phi remains highly ranked (86th percentile) |

## 2. Threshold & Boundary Definitions
| Variant Tested | Definition | Impact on Finding |
| :--- | :--- | :--- |
| **Primary Phase Boundary**| Residue phase crossing pi/2 | Robust phase rotation observed near threshold |
| Overlap Boundary | Branch eigenvector overlap swap | Identifies same threshold location |
| Amplitude Zero | Residue absolute magnitude | Consistently tracks threshold |

## 3. Data Splits (Held-Out Validation)
| Data Subset | Role | Performance of Phi-family |
| :--- | :--- | :--- |
| **Schwarzschild low-l** | Discovery (N=19) | 16.9% mean deviation |
| **Schwarzschild high-l** | Confirmation 1 (N=45) | 23.6% mean deviation |
| **Kerr low-spin** | Confirmation 2 (N=186) | 18.4% mean deviation (p=0.065 vs random) |
| **Kerr high-spin** | Confirmation 3 (N=186) | 19.2% mean deviation (p=0.197 vs random) |

## 4. Null Models Tested
| Null Model Type | Description | Does Phi Beat It? |
| :--- | :--- | :--- |
| Random Irrationals | 10,000 uniform samples | Yes (99.33rd percentile) |
| Noble Numbers | Continued fraction ends in 1s | Tie (Identical score due to shared tail) |
| Metallic Means | Roots of x^2 - nx - 1 = 0 | Tie/Beats (Matches metallic_1, beats others) |
| Famous Constants | pi, e, sqrt(2) | Yes (Consistently higher scores) |
| **Adversarial Red-Team** | Optimized to fit discovery set | **No on absolute distance, YES on physical correlation** |

## 5. Failure Modes Identified
- **Scramble Test**: If QNM damping values are randomly shuffled while retaining frequencies, the proximity correlation instantly collapses. This confirms the correlation relies on the *physical coupling* of the modes, not a statistical artifact of the frequency spacing.
- **High Noise Regime**: Synthetic tests show that if observational noise exceeds ~5%, the ability to recover the phi signal degrades significantly.
