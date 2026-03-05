# Physics Research Pipeline: Quasi-Normal Modes & The Golden Ratio

This repository contains the complete, reproducible computational pipeline supporting the findings in the manuscript:
**"A Conjectural Chain from Bohr–Sommerfeld Quantization to Graviton Mass via KAM Stability on Black Hole Horizons"**

## Overview

The scripts in this repository perform a series of rigorous statistical and physical robustness tests on the observed relationship between black hole quasi-normal mode (QNM) frequencies and the Golden Ratio ($\phi$). The pipeline is designed to eliminate analyst bias, test against adversarial models, and ensure the findings are not statistical artifacts.

## Pipeline Components

*   **`exp1_irrational_benchmark.py`**: A dense benchmark testing $\phi$ against 10,000 random irrationals, metallic means, and noble numbers to verify its unique selection.
*   **`exp2_ablation_study.py`**: Tests the robustness of the KAM-style stability metric under different definitions ($q^1$, $q^2$, and $q^3$ penalties).
*   **`exp3_synthetic_recovery.py`**: Validates that the pipeline can recover known planted signals across varying noise floors.
*   **`exp4_multi_split_validation.py`**: Tests predictive capability across four independent data splits (Schwarzschild vs Kerr, low-$l$ vs high-$l$).
*   **`exp5_blind_ranking.py`**: Eliminates analyst bias by evaluating anonymous candidate constants.
*   **`exp6_failure_mode_scramble.py`**: Scramble control test that randomizes damping assignments to prove the correlation relies on specific physical mode identities.
*   **`exp7_adversarial_optimizer.py`**: Finds the best possible non-$\phi$ constant family that fits the discovery data, and tests it on held-out data to rule out overfitting.
*   **`exp8_per_sector_correlations.py`**: Extracts per-sector (scalar, EM, gravitational) correlations from the Kerr dataset.

## Reproducibility

You can run the entire pipeline end-to-end (including unit tests and report generation) by executing:
```bash
python run_pipeline.py
```

This will output a `PIPELINE_FINAL_REPORT.md` in the `results/` directory, complete with SHA-256 hashes of all generated CSVs for provenance tracking.

## Dependencies

*   `numpy`
*   `scipy`
*   `pandas`
*   `matplotlib`
*   `qnm` (Stein, 2019)
