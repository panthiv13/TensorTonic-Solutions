import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    
    X = np.array(X, dtype=float)

    means = np.mean(X, axis=0)
    centered = X - means

    covariance = (centered.T @ centered) / (len(X) - 1)

    std = np.sqrt(np.diag(covariance))

    correlation = covariance / np.outer(std, std)

    return correlation

    pass