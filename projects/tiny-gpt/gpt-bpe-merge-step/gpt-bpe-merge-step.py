def merge_most_frequent(ids: list, new_id: int) -> tuple:
    
    # Step 1: Find neighbouring pairs
    pairs = list(zip(ids, ids[1:]))

    # Step 2: Count each pair
    counts = {}

    for pair in pairs:
        counts[pair] = counts.get(pair, 0) + 1

    # Step 3: Find the most frequent pair
    best_pair = max(counts, key=counts.get)

    # Step 4: Merge the pair
    new_ids = []
    i = 0

    while i < len(ids):
        if i < len(ids) - 1 and (ids[i], ids[i+1]) == best_pair:
            new_ids.append(new_id)
            i += 2
        else:
            new_ids.append(ids[i])
            i += 1

    return best_pair, new_ids

    pass
