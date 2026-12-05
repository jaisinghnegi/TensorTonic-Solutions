from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    if not x:
        raise ValueError("Input list cannot be empty.")
    x_arr = np.asarray(x)
    count = Counter(x_arr)
    frequency = max(count.values())
    mode = min(value for value,count in count.items() if count == frequency)
    return {
        "mean": float(np.mean(x)),
        "median": float(np.median(x)),
        "mode": float(mode),
    }