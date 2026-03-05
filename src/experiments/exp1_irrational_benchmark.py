import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

import numpy as np
import pandas as pd
from src.config import SEED, CONSTANTS, N_RANDOM_IRRATIONALS, R_MIN, R_MAX
from src.metrics import diophantine_score

def run():
    print("Running Exp 1: Dense Irrational Benchmark...")
    np.random.seed(SEED)
    random_irrationals = np.random.uniform(R_MIN, R_MAX, N_RANDOM_IRRATIONALS)
    
    random_scores = np.array([diophantine_score(r) for r in random_irrationals])
    
    results = []
    for name, val in CONSTANTS.items():
        if R_MIN <= val <= R_MAX:
            score = diophantine_score(val)
            percentile = np.mean(random_scores <= score) * 100
            results.append({
                'Constant': name,
                'Value': val,
                'Score': score,
                'Percentile': percentile
            })
            
    df = pd.DataFrame(results).sort_values('Score', ascending=False)
    df.to_csv('pipeline/results/exp1_dense_benchmark.csv', index=False)
    print("Exp 1 Complete. Saved to pipeline/results/exp1_dense_benchmark.csv")
    return df

if __name__ == '__main__':
    run()
