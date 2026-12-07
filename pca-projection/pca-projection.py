import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """

    X = np.array(X, dtype=float)

    # Step 1: Center the data
    mean = np.mean(X, axis=0)
    X_centered = X - mean

    # Step 2: Calculate covariance matrix
    cov = (X_centered.T @ X_centered) / (len(X) - 1)

    # Step 3: Find eigenvalues and eigenvectors
    eigenvalues, eigenvectors = np.linalg.eigh(cov)

    # Step 4: Sort eigenvectors by descending eigenvalues
    idx = np.argsort(eigenvalues)[::-1]
    eigenvectors = eigenvectors[:, idx]

    # Select top-k components
    W = eigenvectors[:, :k]

    # Step 5: Project the centered data
    projected = X_centered @ W

    return projected.tolist()

    pass