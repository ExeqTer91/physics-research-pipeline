import numpy as np

# Random seeds
SEED = 42

# Range for mass ratio r = M2/Ms
R_MIN = 0.2
R_MAX = 3.0

# Number of samples for dense benchmarks
N_RANDOM_IRRATIONALS = 10000

# Noise levels for synthetic recovery tests
NOISE_LEVELS = [0.001, 0.01, 0.05, 0.1]

# Famous constants to test
PHI = (1 + np.sqrt(5)) / 2
CONSTANTS = {
    'phi': PHI,
    'sqrt(2)': np.sqrt(2),
    'e': np.e,
    'pi': np.pi,
    'silver_ratio': 1 + np.sqrt(2)
}

# Add noble numbers and metallic means
for i in range(1, 4):
    CONSTANTS[f'metallic_{i}'] = (i + np.sqrt(i**2 + 4)) / 2

CONSTANTS['noble_1'] = (1 + 2*PHI)/(3 + PHI)
CONSTANTS['noble_2'] = (2 + 3*PHI)/(1 + 2*PHI)
CONSTANTS['noble_3'] = (5 + 2*PHI)/(2 + 3*PHI)
