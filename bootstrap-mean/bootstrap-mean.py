import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
   
 
import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    x = np.array(x, dtype=float)

    rng = np.random.default_rng(seed)
    means = []

    for i in range(n_bootstrap):
        sample = rng.choice(x, size=len(x), replace=True)
        means.append(np.mean(sample))

    lower = np.percentile(means, (1 - ci) / 2 * 100)
    upper = np.percentile(means, (1 + ci) / 2 * 100)

    return {
        "bootstrap_mean": float(np.mean(means)),
        "lower": float(lower),
        "upper": float(upper)
    }

    pass