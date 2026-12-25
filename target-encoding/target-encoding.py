def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    
    # Calculate the mean target for each category
    category_means = {}

    for category in categories:
        if category not in category_means:
            values = []

            for i in range(len(categories)):
                if categories[i] == category:
                    values.append(targets[i])

            category_means[category] = sum(values) / len(values)

    # Replace each category with its mean
    result = []

    for category in categories:
        result.append(float(category_means[category]))

    return result

    pass