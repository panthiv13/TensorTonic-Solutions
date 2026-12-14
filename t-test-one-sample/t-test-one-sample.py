import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    
    n = len(x)

    # Calculate mean
    x_bar = sum(x) / n

    # Calculate sample standard deviation
    variance = sum((i - x_bar) ** 2 for i in x) / (n - 1)
    s = np.sqrt(variance)

    # Check if standard deviation is zero
    if s == 0:
        if x_bar == mu0:
            return 0.0
        else:
            return float(np.sign(x_bar - mu0) * np.inf)

    # Calculate t-statistic
    t = (x_bar - mu0) / (s / np.sqrt(n))

    return float(t)
    
    pass