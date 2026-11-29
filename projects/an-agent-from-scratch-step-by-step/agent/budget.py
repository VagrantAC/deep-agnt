def cost_micros(input_tokens, output_tokens, price_in, price_out):
    return int(round(input_tokens * price_in + output_tokens * price_out))


class Budget:
    def __init__(self):
        self.calls = 0
        self.tokens = 0


    def record(self, input_tokens, output_tokens):
        self.tokens += input_tokens
        self.tokens += output_tokens
        self.calls += 1


def exceeded(budget, max_calls=None, max_tokens=None):
    if max_calls is not None and budget.calls > max_calls:
        return "calls: {} of {}".format(budget.calls, max_calls)
    elif max_tokens is not None and budget.tokens > max_tokens:
        return "tokens: {} of {}".format(budget.tokens, max_tokens)
    else:
        return None


def check_budget(budget, max_calls=None, max_tokens=None):
    res = exceeded(budget, max_calls, max_tokens)
    if res is None:
        return None
    raise BudgetExceeded(res)
