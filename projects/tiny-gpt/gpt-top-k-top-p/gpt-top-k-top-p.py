import torch


def filter_logits(logits: torch.Tensor, temperature: float, top_k: int, top_p: float) -> torch.Tensor:

    # 1. Apply temperature
    logits = logits / temperature

    # 2. Apply top-k
    if top_k > 0:
        k = min(top_k, logits.shape[-1])
        threshold = torch.topk(logits, k, dim=-1).values[..., -1:]
        logits = torch.where(logits >= threshold, logits, float('-inf'))

    # 3. Convert logits into probabilities
    probs = torch.softmax(logits, dim=-1)

    # 4. Apply top-p
    if top_p < 1.0:
        sorted_probs, indices = torch.sort(probs, descending=True, dim=-1)
        cumulative = torch.cumsum(sorted_probs, dim=-1)

        remove = cumulative - sorted_probs >= top_p
        sorted_probs[remove] = 0

        probs = torch.zeros_like(probs).scatter(-1, indices, sorted_probs)

    # 5. Normalize probabilities
    probs = probs / probs.sum(dim=-1, keepdim=True)

    return probs
