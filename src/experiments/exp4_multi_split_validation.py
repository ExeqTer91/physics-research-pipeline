import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

import numpy as np
import pandas as pd
from src.config import CONSTANTS

def min_dev(val, fam):
    return min([abs(val - f)/f for f in fam if f > 0])

def generate_family(base):
    return [1/base**2, 1/base, 1, base, base**2, base**3]

def run():
    print("Running Exp 4: Multi-Split Held-Out Validation...")
    
    try:
        # Load the CSVs generated earlier in the workspace
        df_schw = pd.read_csv('schwarzschild_all_ratios.csv')
        df_kerr = pd.read_csv('kerr_qnm_ratios_vs_spin.csv')
    except Exception as e:
        print("Warning: QNM datasets not found. Skipping Exp 4.")
        return None
        
    # Split definitions
    # 1. Discovery: Schwarzschild low-l (l <= 4)
    # 2. Conf 1: Schwarzschild high-l (l > 4)
    # 3. Conf 2: Kerr low-spin (a <= 0.5)
    # 4. Conf 3: Kerr high-spin (a > 0.5)
    
    disc_mask = (df_schw['l_high'] <= 4)
    disc_ratios = df_schw[disc_mask]['ratio'].values
    conf1_ratios = df_schw[~disc_mask]['ratio'].values
    
    kerr_n0 = df_kerr[df_kerr['n'] == 0]
    conf2_ratios = kerr_n0[kerr_n0['spin_a'] <= 0.5]['ratio'].values
    conf3_ratios = kerr_n0[kerr_n0['spin_a'] > 0.5]['ratio'].values
    
    splits = {
        'Discovery (Schw low-l)': disc_ratios,
        'Conf 1 (Schw high-l)': conf1_ratios,
        'Conf 2 (Kerr low-spin)': conf2_ratios,
        'Conf 3 (Kerr high-spin)': conf3_ratios
    }
    
    phi_fam = generate_family(CONSTANTS['phi'])
    
    results = []
    np.random.seed(42)
    
    # 1000 random families
    rand_bases = np.random.uniform(1.1, 3.0, 1000)
    rand_fams = [generate_family(b) for b in rand_bases]
    
    for split_name, ratios in splits.items():
        if len(ratios) == 0: continue
        
        phi_dev = np.mean([min_dev(r, phi_fam) for r in ratios])
        
        # Test against random families
        rand_devs = []
        for fam in rand_fams:
            rand_devs.append(np.mean([min_dev(r, fam) for r in ratios]))
            
        p_val = np.mean(np.array(rand_devs) <= phi_dev)
        
        results.append({
            'Split': split_name,
            'N_Pairs': len(ratios),
            'Phi_Mean_Dev_Pct': phi_dev * 100,
            'P_Value': p_val
        })
        
    df = pd.DataFrame(results)
    df.to_csv('pipeline/results/exp4_multi_split_validation.csv', index=False)
    print("Exp 4 Complete. Saved to pipeline/results/exp4_multi_split_validation.csv")
    return df

if __name__ == '__main__':
    run()
