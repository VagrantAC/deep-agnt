def split_prompt(system):
    before, sep, after = system.partition(RULES_HEADER)
    return before, sep + after


def cacheable_share(systems):
    s = systems[0]
    s_len = 0 if len(systems) == 1 else len(s)
    total_len = len(s)
    for i in range(len(systems)-1):
        t_s = systems[i+1]
        total_len += len(t_s)

        for j in range(min(s_len, len(t_s))):
            if t_s[j] != s[j]:
                s_len = j
    avg_len = total_len / len(systems)
    return s_len / avg_len
