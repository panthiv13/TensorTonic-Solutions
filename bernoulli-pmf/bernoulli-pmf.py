import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """

    pmf = [1-p if i == 0 else p if i == 1 else 0 for i in x]

    return {
        "pmf": pmf,
        "mean": p,
        "variance": p * (1-p)
    }

    pass