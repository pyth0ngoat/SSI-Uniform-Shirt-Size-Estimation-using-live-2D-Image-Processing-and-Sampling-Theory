import pandas as pd
import numpy as np

def cohend(d1, d2):
    n1, n2 = len(d1), len(d2)
    s1, s2 = np.var(d1, ddof=1), np.var(d2, ddof=1)
    s = np.sqrt(((n1 - 1) * s1 + (n2 - 1) * s2) / (n1 + n2 - 2))
    u1, u2 = np.mean(d1), np.mean(d2)
    return (u1 - u2) / s

# To match Cohen's d approx 3.24
# Let's test
from scipy import stats
boy_h = np.random.normal(175.8, 5, 42)
girl_h = np.random.normal(157.6, 5, 26)
print(cohend(boy_h, girl_h))
