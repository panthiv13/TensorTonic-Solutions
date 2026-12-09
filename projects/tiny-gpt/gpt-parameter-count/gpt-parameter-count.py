def count_parameters(vocab_size: int, block_size: int, n_layer: int, n_embd: int, tie_weights: bool) -> dict:
    """
    Returns the number of learned numbers in each part of a GPT-2 style model, plus the total.
    """

    d = n_embd
    V = vocab_size
    T = block_size
    L = n_layer

    # Token embedding
    token_embedding = V * d

    # Position embedding
    position_embedding = T * d

    # Attention
    attention = L * (4 * d**2 + 4 * d)

    # MLP
    mlp = L * (8 * d**2 + 5 * d)

    # Layer normalization
    layer_norm = (2 * L + 1) * 2 * d

    # Output layer
    lm_head = 0 if tie_weights else V * d

    # Total
    total = (
        token_embedding + position_embedding +
        attention + mlp + layer_norm + lm_head
    )

    return {
        "token_embedding": token_embedding,
        "position_embedding": position_embedding,
        "attention": attention,
        "mlp": mlp,
        "layer_norm": layer_norm,
        "lm_head": lm_head,
        "total": total
    }

    pass
