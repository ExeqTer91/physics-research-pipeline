import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

import numpy as np
import pandas as pd
from src.config import SEED, CONSTANTS
from src.metrics import diophantine_score

def run():
    print("Running Exp 5: Blind Ranking Evaluation...")
    np.random.seed(SEED)
    
    # Prepare blind candidates
    candidates = {}
    for name, val in CONSTANTS.items():
        candidates[name] = val
        
    # Add a few decoys (rational approx of phi, rational approx of sqrt2)
    candidates['decoy_phi_rational'] = 1.618
    candidates['decoy_sqrt2_rational'] = 1.414
    candidates['decoy_perturbed_phi'] = CONSTANTS['phi'] + 0.01
    
    # Hide labels
    keys = list(candidates.keys())
    np.random.shuffle(keys)
    
    blind_map = {f"C_{np.random.randint(1000, 9999)}": k for k in keys}
    
    scores = []
    for alias, true_name in blind_map.items():
        val = candidates[true_name]
        if 0.2 <= val <= 3.0:
            s = diophantine_score(val)
            scores.append({
                'Alias': alias,
                'Value': val,
                'Score': s,
                'True_Identity': true_name
            })
            
    df = pd.DataFrame(scores).sort_values('Score', ascending=False)
    
    # We drop true identity for the blind export, and keep it in a separate secrets file
    blind_df = df[['Alias', 'Value', 'Score']]
    blind_df.to_csv('pipeline/results/exp5_blind_ranking.csv', index=False)
    
    df.to_csv('pipeline/results/exp5_unblinded_ranking.csv', index=False)
    
    print("Exp 5 Complete. Saved blind and unblinded rankings.")
    return df

if __name__ == '__main__':
    run()
