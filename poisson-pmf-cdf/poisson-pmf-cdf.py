import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """

    # Calculate PMF
    pmf = (math.exp(-lam) * (lam ** k)) / math.factorial(k)

    # Calculate CDF
    cdf = 0

    for i in range(k + 1):
        probability = (math.exp(-lam) * (lam ** i)) / math.factorial(i)
        cdf = cdf + probability

    return {
        "pmf": round(pmf, 6),
        "cdf": round(cdf, 6)
    }
    pass