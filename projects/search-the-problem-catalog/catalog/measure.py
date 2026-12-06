def rank_of(ranking, wanted):
    for i in range(len(ranking)):
        if ranking[i] in wanted:
            return i+1
    return None
