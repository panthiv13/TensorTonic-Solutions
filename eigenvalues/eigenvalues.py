import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """

    # Convert matrix into a NumPy array
    matrix = np.array(matrix)

    # Calculate eigenvalues
    eigenvalues = np.linalg.eigvals(matrix)

    # Sort eigenvalues
    eigenvalues = np.sort(eigenvalues)

    # Return only real values
    return np.real(eigenvalues)
    
    pass