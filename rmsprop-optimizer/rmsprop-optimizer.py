import numpy as np

def rmsprop_step(
    w: list,
    g: list,
    s: list,
    lr: float = 0.001,
    beta: float = 0.9,
    eps: float = 1e-8,
) -> tuple[list, list]:
    """
    Returns (new_w, new_s) with the same shapes as the inputs.
    """

    # Convert inputs to NumPy arrays
    w = np.array(w, dtype=float)
    g = np.array(g, dtype=float)
    s = np.array(s, dtype=float)

    # Step 1: Update squared-gradient memory
    new_s = beta * s + (1 - beta) * (g ** 2)

    # Step 2: Update weights
    new_w = w - (lr / np.sqrt(new_s + eps)) * g

    # Return updated weights and memory
    return new_w.tolist(), new_s.tolist()

    pass