def rank_of(ranking, wanted):
    for i in range(len(ranking)):
        if ranking[i] in wanted:
            return i+1
    return None


def recall_at(ranks, k):
    if len(ranks) == 0:
        return 0.0

    count = 0
    for rank in ranks:
        if rank is not None and rank <= k:
            count += 1

    return count / len(ranks)


def mrr(ranks):
    if len(ranks) == 0:
        return 0.0

    count = 0
    for rank in ranks:
        if rank is not None:
            count += 1 / rank
    
    return count / len(ranks)
