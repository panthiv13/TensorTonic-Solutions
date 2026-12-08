import torch


def next_token_loss(logits: torch.Tensor, targets: torch.Tensor) -> float:
    """
    Returns the mean cross-entropy over every position whose target is not -1.
    """

    logits = logits.reshape(-1, logits.size(-1))
    targets = targets.reshape(-1).long()

    loss = torch.nn.functional.cross_entropy(
        logits, targets, ignore_index=-1
    )

    return loss.item()

    
    pass
