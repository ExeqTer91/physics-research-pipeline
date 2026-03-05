import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

import numpy as np
import pandas as pd
from scipy import stats

def run():
    print("Running Exp 6: Failure Mode Map (Scramble Test)...")
    
    try:
        df_kerr = pd.read_csv('kerr_qnm_ratios_vs_spin.csv')
    except Exception as e:
        print("Warning: Kerr QNM dataset not found. Skipping Exp 6.")
        return None
        
    # We want to show that the correlation breaks if we scramble the dampings
    # but keep the frequencies (and thus the phi-distances) exactly the same.
    # This proves the signal is physical, not a statistical artifact.
    
    np.random.seed(42)
    spins = df_kerr['spin_a'].unique()
    
    results = []
    
    for a in spins:
        subset = df_kerr[(df_kerr['spin_a'] == a) & (df_kerr['n'] == 0)]
        if len(subset) < 5: continue
        
        d_phi = subset['d_phi'].values
        damping = subset['max_damping'].values
        
        # True correlation
        true_r, true_p = stats.pearsonr(d_phi, damping)
        
        # Scrambled correlations (1000 iterations)
        scrambled_rs = []
        for _ in range(1000):
            shuffled_damping = np.random.permutation(damping)
            r, _ = stats.pearsonr(d_phi, shuffled_damping)
            scrambled_rs.append(r)
            
        mean_scramble = np.mean(scrambled_rs)
        std_scramble = np.std(scrambled_rs)
        
        # How many sigmas away is the true correlation?
        z_score = (true_r - mean_scramble) / std_scramble if std_scramble > 0 else 0
        
        results.append({
            'spin_a': a,
            'N_pairs': len(subset),
            'True_Pearson_r': true_r,
            'True_P_value': true_p,
            'Mean_Scrambled_r': mean_scramble,
            'Z_Score': z_score,
            'Signal_Maintained': "YES" if z_score > 2 else "NO (Failure Mode)"
        })
        
    df = pd.DataFrame(results)
    df.to_csv('pipeline/results/exp6_scramble_test.csv', index=False)
    
    with open('pipeline/results/exp6_report.txt', 'w') as f:
        f.write("Failure Mode Map: Damping Scramble Test\n")
        f.write("If we randomize which damping values belong to which mode, does the correlation survive?\n\n")
        for _, row in df.iterrows():
            f.write(f"a/M = {row['spin_a']:.2f}: True r = {row['True_Pearson_r']:+.3f} | Scrambled r = {row['Mean_Scrambled_r']:+.3f} (Z = {row['Z_Score']:.1f}) -> {row['Signal_Maintained']}\n")
            
    print("Exp 6 Complete. Saved to pipeline/results/exp6_scramble_test.csv")
    return df

if __name__ == '__main__':
    run()
