def codes_only(ticket):
    system = f"{TASK_LINE}\n\nThe queues are: {', '.join(CODES)}.\n\n{ANSWER_LINE}"
    messages = [{"role": "user", "content": "Ticket: " + ticket}]
    return system, messages


def legend():
    return "\n".join(f"{code}: {meaning}" for code, meaning in CODES.items())


def with_legend(ticket):
    system = f"{TASK_LINE}\n\nQueues:\n{legend()}\n\n{ANSWER_LINE}"
    messages = [{"role": "user", "content": "Ticket: " + ticket}]
    return system, messages
