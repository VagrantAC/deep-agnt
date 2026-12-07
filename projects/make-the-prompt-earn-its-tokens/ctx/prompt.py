def codes_only(ticket):
    system = f"{TASK_LINE}\n\nThe queues are: {', '.join(CODES)}.\n\n{ANSWER_LINE}"
    messages = [{"role": "user", "content": "Ticket: " + ticket}]
    return system, messages
