import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    
    # Calculate probability of exactly k successes
    pmf = (
        math.comb(n, k)
        * (p ** k)
        * ((1 - p) ** (n - k))
    )

    # Calculate probability of k or fewer successes
    cdf = 0

    for i in range(k + 1):
        probability = (
            math.comb(n, i)
            * (p ** i)
            * ((1 - p) ** (n - i))
        )
        cdf += probability

    return {
        "pmf": pmf,
        "cdf": cdf
    }

    pass