import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

import numpy as np
import pandas as pd
from src.config import SEED, NOISE_LEVELS, CONSTANTS
from src.metrics import diophantine_score

def generate_synthetic_data(planted_ratio, noise_level, n_samples=50):
    base_masses = np.random.uniform(0.1, 2.0, n_samples)
    coupled_masses = base_masses * planted_ratio
    coupled_masses += np.random.normal(0, noise_level, n_samples)
    return coupled_masses / base_masses

def run():
    print("Running Exp 3: Synthetic Data Recovery...")
    np.random.seed(SEED)
    
    signals_to_test = {
        'phi': CONSTANTS['phi'],
        'sqrt(2)': CONSTANTS['sqrt(2)'],
        'rational_1.5': 1.5
    }
    
    results = []
    for name, true_val in signals_to_test.items():
        for noise in NOISE_LEVELS:
            ratios = generate_synthetic_data(true_val, noise)
            recovered = np.mean(ratios)
            score = diophantine_score(recovered)
            error = abs(recovered - true_val)
            
            results.append({
                'Planted_Signal': name,
                'True_Value': true_val,
                'Noise': noise,
                'Recovered': recovered,
                'Abs_Error': error,
                'KAM_Score': score
            })
            
    df = pd.DataFrame(results)
    df.to_csv('pipeline/results/exp3_synthetic_recovery.csv', index=False)
    print("Exp 3 Complete. Saved to pipeline/results/exp3_synthetic_recovery.csv")
    return df

if __name__ == '__main__':
    run()
