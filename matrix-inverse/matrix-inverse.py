import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """

    A = np.array(A, dtype=float)
    n = len(A)

    I = np.eye(n)

    M = np.concatenate((A, I), axis=1)

    for i in range(n):

        pivot = i + np.argmax(np.abs(M[i:, i]))

        if abs(M[pivot, i]) < 1e-12:
            return None

        M[[i, pivot]] = M[[pivot, i]]

        M[i] = M[i] / M[i, i]

        for j in range(n):
            if j != i:
                M[j] = M[j] - M[j, i] * M[i]

    return M[:, n:]

    pass