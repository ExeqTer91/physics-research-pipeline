import numpy as np

def diophantine_score(r, max_q=12, power=2):
    """
    Computes a KAM-style stability score based on distance from low-order rationals.
    Higher distance = more stable (less resonant).
    S(r) = min_{q<=max_q} (q^power * |r - p/q|)
    """
    min_dist = np.inf
    for q in range(1, max_q + 1):
        p = round(r * q)
        dist = (q**power) * abs(r - p/q)
        if dist < min_dist:
            min_dist = dist
    return min_dist

def fractional_part_score(r):
    """Simplest baseline: distance to nearest integer."""
    return abs(r - round(r))

def continued_fraction_depth_score(r, max_depth=10):
    """
    Heuristic to measure 'irrationality depth'. 
    Counts how many terms before continued fraction term > 10.
    """
    x = r
    depth = 0
    for _ in range(max_depth):
        a = np.floor(x)
        x = x - a
        if x < 1e-10:
            break
        x = 1/x
        if x > 10:
            break
        depth += 1
    return depth
