import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
 
    # Convert input into a NumPy array
    arr = np.array(matrix, dtype=float)

    # Calculate the norm
    if norm_type == "l1":
        norm = np.sum(np.abs(arr), axis=axis, keepdims=True)

    elif norm_type == "l2":
        norm = np.sqrt(np.sum(arr ** 2, axis=axis, keepdims=True))

    elif norm_type == "max":
        norm = np.max(np.abs(arr), axis=axis, keepdims=True)

    else:
        raise ValueError("Unsupported norm_type")

    # Avoid division by zero
    norm = np.where(norm == 0, 1, norm)

    # Normalize the matrix
    return arr / norm

    pass