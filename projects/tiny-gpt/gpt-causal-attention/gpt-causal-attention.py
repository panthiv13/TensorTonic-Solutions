import math
import torch


def causal_attention(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor) -> tuple:
    """
    Returns (output, weights) where each position attends only to itself and earlier positions.
    """
    
     # 1. Calculate attention scores
    scores = q @ k.transpose(-2, -1)

    # 2. Scale the scores
    d = q.shape[-1]
    scores = scores / math.sqrt(d)

    # 3. Create a causal mask
    T = q.shape[-2]
    mask = torch.triu(
        torch.ones(T, T, dtype=torch.bool, device=q.device),
        diagonal=1
    )

    # 4. Block future positions
    scores = scores.masked_fill(mask, float('-inf'))

    # 5. Apply softmax
    weights = torch.softmax(scores, dim=-1)

    # 6. Calculate output
    output = weights @ v

    return output, weights

    pass
