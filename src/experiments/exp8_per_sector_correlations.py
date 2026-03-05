import pandas as pd
from scipy import stats

try:
    df = pd.read_csv('kerr_qnm_ratios_vs_spin.csv')
    df_n0 = df[df['n'] == 0]
    
    sectors = {
        'scalar': 0,
        'EM': -1,
        'grav': -2
    }
    
    print("--- Per-Sector Correlations across all spins ---")
    for name, s_val in sectors.items():
        subset = df_n0[df_n0['s'] == s_val]
        if len(subset) > 5:
            r, p = stats.pearsonr(subset['d_phi'], subset['max_damping'])
            print(f"{name} (s = {s_val}): N = {len(subset)}, r = {r:+.3f}, p = {p:.4e}")
            
except Exception as e:
    print(f"Error: {e}")
