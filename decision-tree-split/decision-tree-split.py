def decision_tree_split(X: list, y: list) -> list:
    """
    Returns the best feature index and threshold.
    """

    best_feature = 0
    best_threshold = 0
    best_gini = float("inf")

    n_features = len(X[0])

    for feature in range(n_features):
        values = sorted(set(row[feature] for row in X))

        for i in range(len(values) - 1):
            threshold = (values[i] + values[i + 1]) / 2

            left = []
            right = []

            for j in range(len(X)):
                if X[j][feature] <= threshold:
                    left.append(y[j])
                else:
                    right.append(y[j])

            def gini(group):
                if len(group) == 0:
                    return 0

                score = 1
                for label in set(group):
                    p = group.count(label) / len(group)
                    score -= p ** 2

                return score

            total = len(left) + len(right)
            score = (len(left) * gini(left) + len(right) * gini(right)) / total

            if score < best_gini:
                best_gini = score
                best_feature = feature
                best_threshold = threshold

    return [best_feature, best_threshold]
    pass