import numpy as np

def solve_poles(Ms, eps, M2=1.0):
    """
    Solves for the poles of the 2x2 propagator matrix:
    P(k^2) = [[k^2 - M2^2, eps * M2 * Ms],
              [eps * M2 * Ms, k^2 - Ms^2]]
    Returns (pole_tensor, res_tensor, pole_scalar, res_scalar)
    """
    X = M2 * Ms
    b = -(M2**2 + Ms**2)
    c = M2**2 * Ms**2 - (eps * X)**2
    
    disc = b**2 - 4*c
    if disc >= 0:
        p1 = (-b + np.sqrt(disc)) / 2
        p2 = (-b - np.sqrt(disc)) / 2
    else:
        p1 = (-b + 1j * np.sqrt(-disc)) / 2
        p2 = (-b - 1j * np.sqrt(-disc)) / 2
        
    def res(m2):
        denom = 2*m2 + b
        return (m2 - Ms**2)/denom if denom != 0 else 0
        
    r1, r2 = res(p1), res(p2)
    
    # Tensor dominant is the one with highest overlap with mode 1
    if abs(r1) > abs(r2):
        return p1, r1, p2, r2
    else:
        return p2, r2, p1, r1
