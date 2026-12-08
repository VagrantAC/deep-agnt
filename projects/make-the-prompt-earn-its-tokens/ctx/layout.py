def split_prompt(system):
    before, sep, after = system.partition(RULES_HEADER)
    return before, sep + after
