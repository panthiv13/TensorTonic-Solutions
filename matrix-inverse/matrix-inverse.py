
import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:

    A = np.array(A, dtype=float)
    n = len(A)

    M = np.concatenate((A, np.eye(n)), axis=1)

    for i in range(n):

        pivot = i + np.argmax(np.abs(M[i:, i]))

        if abs(M[pivot, i]) < 1e-12:
            return None

        M[[i, pivot]] = M[[pivot, i]]

        M[i] = M[i] / M[i, i]

        factors = M[:, i].copy()
        factors[i] = 0

        M = M - factors[:, None] * M[i]

    return M[:, n:]

pass