import math
import torch


def multi_head_causal_attention(x: torch.Tensor, w_qkv: torch.Tensor, b_qkv: torch.Tensor,
                                w_proj: torch.Tensor, b_proj: torch.Tensor, heads: int) -> torch.Tensor:
    """
    Returns a (B, T, D) tensor: causal self-attention with several heads, merged and projected.
    """

    # 1. Get dimensions
    D = x.shape[-1]
    T = x.shape[-2]
    h = D // heads

    # 2. Calculate Q, K and V
    qkv = x @ w_qkv + b_qkv
    q, k, v = qkv.split(D, dim=-1)

    # 3. Split into attention heads
    q = q.reshape(*x.shape[:-2], T, heads, h).transpose(-3, -2)
    k = k.reshape(*x.shape[:-2], T, heads, h).transpose(-3, -2)
    v = v.reshape(*x.shape[:-2], T, heads, h).transpose(-3, -2)

    # 4. Calculate attention scores
    scores = q @ k.transpose(-2, -1)
    scores = scores / math.sqrt(h)

    # 5. Create causal mask
    mask = torch.triu(
        torch.ones(T, T, dtype=torch.bool, device=x.device),
        diagonal=1
    )

    scores = scores.masked_fill(mask, float('-inf'))

    # 6. Apply softmax and calculate attention output
    weights = torch.softmax(scores, dim=-1)
    output = weights @ v

    # 7. Merge attention heads
    output = output.transpose(-3, -2)
    output = output.reshape(*x.shape[:-2], T, D)

    # 8. Final output projection
    output = output @ w_proj + b_proj

    return output.float()

    pass
