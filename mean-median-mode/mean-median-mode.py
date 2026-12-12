from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean = np.mean(x)
    x.sort()
    median = x[len(x) // 2] if len(x) % 2 == 1 else (x[(len(x) - 1) // 2] + x[len(x) // 2]) / 2
    mode = max(Counter(x), key=Counter(x).get)
    return {
        'mean': mean,
        'median': median,
        'mode': mode
    }