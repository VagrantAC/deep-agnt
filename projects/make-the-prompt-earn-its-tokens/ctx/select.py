def rule_questions(ticket, rules):
    questions = {}
    for i in range(len(rules)):
        rule = rules[i]
        questions[str(i)] = {
            "type": "score",
            "instructions": rule,
            "criteria": ["does not apply", "might apply", "applies"],
        }

    return questions
