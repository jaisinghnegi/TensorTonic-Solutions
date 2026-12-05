import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.array(x, dtype = float)
    diff = (x-np.mean(x))
    variance = float(np.sum(diff**2))/(x.size-1)
    deviation = float(np.sqrt(variance))
    return {"variance":variance , "standard_deviation" : deviation}
    pass