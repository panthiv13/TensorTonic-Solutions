import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """

    # Convert input to NumPy array
    X = np.array(X, dtype=float)

    # Center each feature by subtracting its mean
    X_centered = X - np.mean(X, axis=0)

    # Calculate sample covariance matrix
    cov = (X_centered.T @ X_centered) / (X.shape[0] - 1)

    return cov

    pass