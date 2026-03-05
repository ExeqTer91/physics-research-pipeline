import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

import numpy as np
import pandas as pd
from src.config import SEED, CONSTANTS, R_MIN, R_MAX
from src.metrics import diophantine_score

def run():
    print("Running Exp 2: Ablation Study...")
    
    # We will test variations of the stability score
    # 1. q^1 penalty
    # 2. q^2 penalty (default)
    # 3. q^3 penalty
    
    variations = [
        ('q^1_penalty', lambda r: diophantine_score(r, power=1)),
        ('q^2_penalty', lambda r: diophantine_score(r, power=2)),
        ('q^3_penalty', lambda r: diophantine_score(r, power=3)),
    ]
    
    np.random.seed(SEED)
    random_rs = np.random.uniform(R_MIN, R_MAX, 5000)
    
    ablation_results = []
    for name, val in CONSTANTS.items():
        if not (R_MIN <= val <= R_MAX): continue
        row = {'Constant': name, 'Value': val}
        
        for var_name, var_func in variations:
            rand_scores = np.array([var_func(r) for r in random_rs])
            score = var_func(val)
            percentile = np.mean(rand_scores <= score) * 100
            row[f'{var_name}_score'] = score
            row[f'{var_name}_percentile'] = percentile
            
        ablation_results.append(row)
        
    df = pd.DataFrame(ablation_results)
    df.to_csv('pipeline/results/exp2_ablation.csv', index=False)
    print("Exp 2 Complete. Saved to pipeline/results/exp2_ablation.csv")
    return df

if __name__ == '__main__':
    run()
